# AvatarInputHandler.DynamicCameras.free_camera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.free_camera
- **Objects:** 259
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.free_camera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/free_camera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CameraWithSettings", 
    "CommandMapping", 
    "FreeVideoCamera", 
    "GUI", 
    "IBattleSessionProvider", 
    "KeySensor", 
    "Keys", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "Settings", 
    "Vector3", 
    "VideoCamera", 
    "_AlignerToLand", 
    "_DEFAULT_SPEED_LEVEL_LIMITS", 
    "_InertiaScalar", 
    "_SensitivityLimit", 
    "_SensitivityLimitKeySensor", 
    "_VariableHeightAlignerToLand", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "division", 
    "getCameraAsSettingsHolder", 
    "getVirtualKey", 
    "isPlayerAvatar", 
    "lmap", 
    "logging", 
    "math", 
    "math_utils", 
    "random", 
    "readFloat"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._baseCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._cfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._reloadConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._userCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_FreeVideoCamera__getSideCollisions", 
    "_FreeVideoCamera__handleAdvancedCollision", 
    "_FreeVideoCamera__initMovementSensors", 
    "_FreeVideoCamera__onMappingChanged", 
    "_FreeVideoCamera__raycastTo", 
    "_FreeVideoCamera__readCollisionSettings", 
    "_FreeVideoCamera__updateProperties", 
    "_applyMouseSensitivityFromAccount", 
    "_checkSpaceBounds", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleCollision", 
    "_isKeyPressed", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readCfg", 
    "_readConfigs", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readUserCfg", 
    "_update", 
    "aimingSystem", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "reload", 
    "setHeight", 
    "setMinMaxHeight", 
    "setUserConfigValue", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera.VideoCamera", 
    "AvatarInputHandler.DynamicCameras.CameraWithSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__getSideCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lookPoint, pos, rightVector, raycastSideOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, lookDir, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__initMovementSensors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__raycastTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__readCollisionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__updateProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._checkSpaceBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos, endPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._handleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._isKeyPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapping, defaultKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readMovementSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readRotationSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, rotationMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.getAlignerToLandClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setMinMaxHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minHeight, maxHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.addVelocity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.evaluateSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.resetKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3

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

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getAlignedToPointPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rotationMat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getLookAtYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lookAtPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getMovementDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__inertialMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__processBindToVehicleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__resetSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__simpleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__switchBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__toggleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__updateSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._alignHeightUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentPosition, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._checkSpaceBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos, endPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleKeySwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleMoveAndSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readMovementSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readRotationSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, rotationMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readZoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, zoomMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._setupCameraViewProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yprRotation, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getAlignerToLandClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getBasisMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.resetMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.setViewMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MIN_HEIGHT", 
    "_getLandAt", 
    "desiredHeightShift", 
    "disable", 
    "enable", 
    "enableWithFixedHeight", 
    "enabled", 
    "getAlignedPosition", 
    "ignoreTerrain", 
    "setupLandFindingConfig", 
    "updateLandHeight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand._getLandAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.desiredHeightShift

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enableWithFixedHeight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.getAlignedPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.ignoreTerrain

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.setupLandFindingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, upPointDistance, downPointDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.updateLandHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar.integrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, thrustToAdd, currentVelocity, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SensitivityLimit__applySpeedSensitivity", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "setSpeedSensitivity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit._SensitivityLimit__applySpeedSensitivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.setSpeedSensitivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, sensitivity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reloadKeySettings", 
    "setCallback"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera.KeySensor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.evaluateSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.reloadKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newKeyMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_MAX_HEIGHT_CAMERA", 
    "_DEFAULT_MIN_HEIGHT_CAMERA", 
    "_VariableHeightAlignerToLand__isWaterCloser", 
    "_getLandAt", 
    "enableWithFixedHeight", 
    "getAlignedPosition", 
    "setCollisionSkipFlags", 
    "setMinMaxHeight", 
    "updateLandHeight"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera._AlignerToLand"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._VariableHeightAlignerToLand__isWaterCloser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, waterDist, terrainCollision)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._getLandAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.enableWithFixedHeight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.getAlignedPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setCollisionSkipFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setMinMaxHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minHeight, maxHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.updateLandHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.getVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.free_camera.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.free_camera.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> random (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **INHERITS** -> AvatarInputHandler.VideoCamera._AlignerToLand (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setCollisionSkipFlags (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._VariableHeightAlignerToLand__isWaterCloser (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleKeySwitches (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getBasisMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.resetMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.setViewMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.position (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **INHERITS** -> AvatarInputHandler.VideoCamera.VideoCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__readCollisionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__initMovementSensors (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__raycastTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__getSideCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._isKeyPressed (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__onMappingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.setSpeedSensitivity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit._SensitivityLimit__applySpeedSensitivity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.setupLandFindingConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.desiredHeightShift (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.ignoreTerrain (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar.integrate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor - **INHERITS** -> AvatarInputHandler.VideoCamera.KeySensor (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.setCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.reloadKeySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)