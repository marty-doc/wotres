# AvatarInputHandler.DynamicCameras.StrategicCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.StrategicCamera
- **Objects:** 258
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.StrategicCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/StrategicCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "CameraWithSettings", 
    "FovExtended", 
    "ImpulseReason", 
    "LOG_WARNING", 
    "Math", 
    "SPGScrollSmoother", 
    "Settings", 
    "StrategicAimingSystem", 
    "StrategicAimingSystemRemote", 
    "StrategicCamera", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "Vector2", 
    "Vector3", 
    "_CAM_YAW_ROUND", 
    "_DistRangeSetting", 
    "absolute_import", 
    "aih_global_binding", 
    "cameras", 
    "constants", 
    "createOscillatorFromSection", 
    "decimal_round", 
    "division", 
    "getCameraAsSettingsHolder", 
    "getWorldRayAndPoint", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readFloat", 
    "readVec2", 
    "settings_constants"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CTRL_MODE_NAME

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulse, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.readImpulsesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__clearTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__switchFromDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zValue, dist, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._baseCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._cfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._reloadConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._userCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.ImpulseReason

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.getCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.moveTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smoothingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clampMinimalAimingRadius", 
    "disable", 
    "getCamYaw", 
    "handleMovement", 
    "setParallaxModeEnabled", 
    "updateTargetPos", 
    "updateYaw"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.clampMinimalAimingRadius

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clampMinimalAimingRadius(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.getCamYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getCamYaw(self: BigWorld.StrategicAimingSystem) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.StrategicAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.setParallaxModeEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParallaxModeEnabled(self: BigWorld.StrategicAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateTargetPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateTargetPos(self: BigWorld.StrategicAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateYaw(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote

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
    "BigWorld.StrategicAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.StrategicAimingSystemRemote, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.overrideCamDist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideCamDist(self: BigWorld.StrategicAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.StrategicAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "ABSOLUTE_VERTICAL_FOV", 
    "_DYNAMIC_ENABLED", 
    "_SMOOTHING_PIVOT_DELTA_FACTOR", 
    "_StrategicCamera__aimOffset", 
    "_StrategicCamera__applyNoiseImpulse", 
    "_StrategicCamera__calcAimOffset", 
    "_StrategicCamera__calcSmoothingPivotDelta", 
    "_StrategicCamera__cameraUpdate", 
    "_StrategicCamera__enableSwitchers", 
    "_StrategicCamera__getActiveDistRangeForArena", 
    "_StrategicCamera__getCameraAcceleration", 
    "_StrategicCamera__getCameraScrollMultiplier", 
    "_StrategicCamera__getDistRange", 
    "_StrategicCamera__getPivotPosition", 
    "_StrategicCamera__getTransitionCamDist", 
    "_StrategicCamera__readDynamicDistRangeData", 
    "_StrategicCamera__updateCameraYaw", 
    "_StrategicCamera__updateOscillator", 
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
    "calcVisibleAreaRatio", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurSense", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "moveToPosition", 
    "reload", 
    "setMaxDist", 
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

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__enableSwitchers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getActiveDistRangeForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraScrollMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getPivotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pivotHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getTransitionCamDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__readDynamicDistRangeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateCameraYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateOscillator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.calcVisibleAreaRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamTransitionDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurSense

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurrentCamDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getDistRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.moveToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.setMaxDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.teleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.TRANSITION_DIST_HYSTERESIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._CAM_YAW_ROUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_DistRangeSetting(minArenaSize, distRange, scrollMultiplier, acceleration, gameplayID, requiresPoiType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "acceleration", 
    "distRange", 
    "gameplayID", 
    "minArenaSize", 
    "requiresPoiType", 
    "scrollMultiplier"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _DistRangeSetting object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _DistRangeSetting object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.acceleration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.distRange

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.gameplayID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.minArenaSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.requiresPoiType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.scrollMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.createOscillatorFromSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.getWorldRayAndPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.StrategicCamera.readVec2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getDistRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getPivotPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateOscillator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.moveToPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurSense (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.calcVisibleAreaRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamTransitionDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__readDynamicDistRangeData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getActiveDistRangeForArena (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.setMaxDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getTransitionCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurrentCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateCameraYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraScrollMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__enableSwitchers (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.gameplayID (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.minArenaSize (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.distRange (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.requiresPoiType (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.scrollMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote - **INHERITS** -> BigWorld.StrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.overrideCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.ImpulseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **INHERITS** -> BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateTargetPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.getCamYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.clampMinimalAimingRadius (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.setParallaxModeEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera - **IMPORTS** -> math (Runtime module namespace reference)