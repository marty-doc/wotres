# AvatarInputHandler.control_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.control_modes
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:41

## Objects

### AvatarInputHandler.control_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/control_modes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 108, 
  "attribute_names": [
    "AIMING_MODE", 
    "AccountSettings", 
    "AimingSystems", 
    "ArcadeCamera", 
    "ArcadeControlMode", 
    "ArtyCamera", 
    "ArtyControlMode", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraLocationPoint", 
    "CommandMapping", 
    "DeathFreeCamMode", 
    "DebugControlMode", 
    "DualGunCamera", 
    "DualGunControlMode", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EVENT_BUS_SCOPE", 
    "EmptyControlMode", 
    "Enum", 
    "FEEDBACK_EVENT_ID", 
    "FREE_CAM_USES_COUNT", 
    "FreeVideoCamera", 
    "GUI", 
    "GUI_SETTINGS", 
    "GUN_MARKER_FLAG", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "ISettingsCore", 
    "Keys", 
    "LAST_ARTY_CTRL_MODE", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "MagneticAimSettings", 
    "Math", 
    "MultiGunGunControlMode", 
    "POSTMORTEM_MODIFIERS", 
    "PostMortemControlMode", 
    "PostmortemDelay", 
    "PrebattleHighlightsCamera", 
    "PrebattleHighlightsControlMode", 
    "ResMgr", 
    "SPECTATOR_MODE", 
    "SPGAim", 
    "SPGAimEntranceModeOptions", 
    "STRATEGIC_CAMERA", 
    "SniperCamera", 
    "SniperControlMode", 
    "SoundGroups", 
    "StrategicCamera", 
    "StrategicCamerasInterpolator", 
    "StrategicControlMode", 
    "SwitchToPlaces", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "TwinGunControlMode", 
    "VEHICLE_SIEGE_STATE", 
    "Vehicle", 
    "VideoCamera", 
    "VideoCameraControlMode", 
    "_DEFAULT_SPEED_LEVEL_LIMITS", 
    "_GunControlMode", 
    "_MouseVehicleRotator", 
    "_PostmortemSwitchType", 
    "_TrajectoryControlMode", 
    "_buildTexCoord", 
    "_isEnabledChangeModeByScroll", 
    "_logger", 
    "_readCameraTransitionSettings", 
    "_setCameraFluency", 
    "_sign", 
    "_swap", 
    "_xml", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "cameras", 
    "collideDynamicAndStatic", 
    "constants", 
    "dependency", 
    "division", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "g_repeatKeyHandlers", 
    "getFocalPoint", 
    "getSPGShotFlyTime", 
    "getSPGShotResult", 
    "getShotTargetInfo", 
    "gun_marker_ctrl", 
    "logging", 
    "magneticAimProcessor", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "time", 
    "twin_gun_camera", 
    "uniprof", 
    "vehicle_getter", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings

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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.DebugControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getCameraPosition", 
    "getEnabled", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "setCameraPosition", 
    "setForcedGuiControlMode"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.DebugControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.DebugControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.EmptyControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.FEEDBACK_EVENT_ID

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

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.control_modes.FreeVideoCamera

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__getSideCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lookPoint, pos, rightVector, raycastSideOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, lookDir, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__initMovementSensors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__raycastTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__readCollisionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__updateProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.FreeVideoCamera._checkSpaceBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos, endPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.FreeVideoCamera._handleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._isKeyPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapping, defaultKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.FreeVideoCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readMovementSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readRotationSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, rotationMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.FreeVideoCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.FreeVideoCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.getAlignerToLandClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.control_modes.FreeVideoCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.control_modes.FreeVideoCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.setHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.setMinMaxHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minHeight, maxHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.FreeVideoCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IBattleSessionProvider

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

### AvatarInputHandler.control_modes.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.control_modes.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.SPECTATOR_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FOLLOW", 
    "FREECAM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.SPGAimEntranceModeOptions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST", 
    "SETTINGS_OPTIONS", 
    "STRATEGIC", 
    "TRAJECTORY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.TwinGunControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.TwinGunControlMode._CAMERA_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.TwinGunControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.TwinGunControlMode._onActiveGunsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeGuns, switchDelay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.TwinGunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### AvatarInputHandler.control_modes.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Crew and Skills, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.control_modes.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_GunControlMode__curVehicleID", 
    "_GunControlMode__sessionProvider", 
    "_aih", 
    "_aimOffset", 
    "_aimingMode", 
    "_cam", 
    "_cameraTransitionDurations", 
    "_canShot", 
    "_currentMode", 
    "_defaultOffset", 
    "_gunMarker", 
    "_handleShootCmd", 
    "_isEnabled", 
    "_lockedDown", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "currentMode", 
    "destroy", 
    "disable", 
    "enable", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "isEnabled", 
    "onRecreateDevice", 
    "prerequisites", 
    "resetAimingMode", 
    "setAimingMode", 
    "setGunMarkerFlag", 
    "updateGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode._handleShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.currentMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._GunControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._GunControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._MouseVehicleRotator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ROTATION_ACTIVITY_INTERVAL", 
    "_MouseVehicleRotator__cbActivity", 
    "destroy", 
    "handleMouse", 
    "unforceRotation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._MouseVehicleRotator._MouseVehicleRotator__cbActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._MouseVehicleRotator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator"
}

**Additional Topics:** Controls and Input, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.control_modes._MouseVehicleRotator.handleMouse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._MouseVehicleRotator.unforceRotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.control_modes._buildTexCoord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vec4, textureSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes._isEnabledChangeModeByScroll

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (camera, aih)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.getSPGShotFlyTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetPosition, shotVelVector, shotPos, maxDistance, shotVel, vehAttrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.magneticAimProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (previousSimpleTarget=, previousMagneticTarget=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.control_modes.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.control_modes._GunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode._handleShootCmd (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes._GunControlMode.currentMode (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes._GunControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes._GunControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes._GunControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._GunControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes._GunControlMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.control_modes.SPGAimEntranceModeOptions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.control_modes.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.Enum - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Enum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.control_modes.Enum - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.control_modes.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler.control_modes.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.control_modes.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.control_modes.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.show (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.resetProperties (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.speedInfo (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_health (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getSpeed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.reload (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_perks (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.label (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getDescr (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_setups (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.addModel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getAimParams (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.maxHealth (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.delModel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.isAlive (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.stopVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.showShooting (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.startVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onPushed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.isOnFire (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isScout (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.events (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.removeEdge (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getBounds (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.drawEdge (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.Vehicle.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.onDestroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.Vehicle.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.control_modes.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.EmptyControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.FreeVideoCamera - **INHERITS** -> AvatarInputHandler.VideoCamera.VideoCamera (Runtime class __bases__)
- AvatarInputHandler.control_modes.FreeVideoCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__readCollisionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__initMovementSensors (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.FreeVideoCamera.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__raycastTo (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.FreeVideoCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__updateProperties (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__getSideCollisions (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.setHeight (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._isKeyPressed (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera.reload (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__onMappingChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.control_modes.SPECTATOR_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- AvatarInputHandler.control_modes.TwinGunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.TwinGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.TwinGunControlMode._CAMERA_CLS (Runtime class dictionary)
- AvatarInputHandler.control_modes.TwinGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.TwinGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes._MouseVehicleRotator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._MouseVehicleRotator.unforceRotation (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._MouseVehicleRotator.handleMouse (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._MouseVehicleRotator.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._MouseVehicleRotator._MouseVehicleRotator__cbActivity (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.control_modes.DebugControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.DebugControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.getCameraPosition (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DebugControlMode.getEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__getShotIndicatorState (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onGunShotChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__delTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryData (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__switchToNextControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStart (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateIgnoredVehicleIDs (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStop (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRatio (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__needSPGIndicatorUpdate (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDist (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode.getScaleParams (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__initTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes.SwitchToPlaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.control_modes.SwitchToPlaces - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SwitchToPlaces._member_type_ (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicCamerasInterpolator.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicCamerasInterpolator.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicCamerasInterpolator.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode - **INHERITS** -> AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.StrategicControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArcadeControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostMortemControlMode - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.OBSERVE_VEH_DATA (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PostMortemControlMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.control_modes - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.teleport (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.teleportByName (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.onPostmortemActivation (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VideoCameraControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.STRATEGIC_CAMERA - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.control_modes.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **INHERITS** -> AvatarInputHandler.control_modes.VideoCameraControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.showFreeCamHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.canObserveVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.isAttachedOnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__changeVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._raycastToTarget (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__getAliveAllies (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.overridePose (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode.getVehicleFollowTarget (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onMarkersManagerMarkersCreated (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.VideoCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.control_modes - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.control_modes.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler.control_modes.POSTMORTEM_MODIFIERS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode._CAMERA_CLS (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode._MultiGunGunControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MultiGunGunControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes._PostmortemSwitchType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.control_modes._PostmortemSwitchType - **DECLARES_METHOD** -> AvatarInputHandler.control_modes._PostmortemSwitchType._member_type_ (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes.DualGunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DualGunControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DualGunControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DualGunControlMode._CAMERA_CLS (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DualGunControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.DualGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> items._xml (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.control_modes.MagneticAimSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.MagneticAimSettings - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.MagneticAimSettings.getMagneticAngle (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- AvatarInputHandler.control_modes.PostmortemDelay - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.control_modes.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.control_modes.ENTITY_IN_FOCUS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.GUN_MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.control_modes.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.enableLensEffects (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.BinocularsModeDesc (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.recreateCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.CameraLocationPoint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.CameraLocationPoint - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.CameraLocationPoint.keyForSortLocationPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArtyControlMode - **INHERITS** -> AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.ArtyControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArtyControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArtyControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.ArtyControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes - **IMPORTS** -> time (Runtime module namespace reference)
- AvatarInputHandler.control_modes - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)