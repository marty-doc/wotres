# account_helpers.settings_core.settings_storages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.settings_core.settings_storages
- **Objects:** 56
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.settings_core.settings_storages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/settings_storages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AimSettingsStorage", 
    "BattleReplay", 
    "BigWorld", 
    "DialogsInterface", 
    "FOVSettingsStorage", 
    "FovExtended", 
    "ISettingsStorage", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MarkersSettingsStorage", 
    "MessengerSettingsStorage", 
    "ServerSettingsStorage", 
    "TimerConfirmDialogMeta", 
    "VideoSettingsStorage", 
    "absolute_import", 
    "adisp_async", 
    "division", 
    "functools", 
    "g_monitorSettings", 
    "messenger_settings", 
    "weakref"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.AimSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.AimSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.AimSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.AimSettingsStorage.extract

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.AimSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FOV", 
    "apply", 
    "dynamicFOVEnabled", 
    "proxyDynamicFOVEnabled", 
    "proxyFOV"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.FOV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.dynamicFOVEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyDynamicFOVEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, option)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, option)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ISettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "clear", 
    "extract", 
    "store"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ISettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ISettingsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ISettingsStorage.extract

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ISettingsStorage.store

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### account_helpers.settings_core.settings_storages.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MarkersSettingsStorage"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage.extract

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MarkersSettingsStorage"
}

**Additional Topics:** Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "clear", 
    "extract", 
    "store"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.extract

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.store

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ServerSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ServerSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ServerSettingsStorage"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.ServerSettingsStorage.extract

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.ServerSettingsStorage"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.TimerConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "apply", 
    "borderlessSize", 
    "monitor", 
    "refreshRate", 
    "resolution", 
    "videoMode", 
    "videoModeForAdapterOutputIndex", 
    "windowMode", 
    "windowSize"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.borderlessSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.monitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.refreshRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.resolution

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoModeForAdapterOutputIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, adapterOutputIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.settings_storages.g_monitorSettings

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_MonitorSettings__monitorChanged", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MonitorSettings__suitableVideoModes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__suitableWindowSizes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__currentMonitorIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core.settings_storages.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.resetFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.setFovByMultiplier (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.clampFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.FovExtended.horizontalFov (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.FovExtended.enabled (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.instance (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.refreshFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.calculateVerticalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- account_helpers.settings_core.settings_storages - **IMPORTS** -> functools (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages.AimSettingsStorage - **INHERITS** -> account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.AimSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.AimSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.AimSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.AimSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.utils.monitor_settings.MonitorSettings (Instance found in module global namespace)
- account_helpers.settings_core.settings_storages.ISettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.ISettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ISettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ISettingsStorage.clear (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ISettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ISettingsStorage.store (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **INHERITS** -> account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.FOVSettingsStorage.FOV (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyDynamicFOVEnabled (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyFOV (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.FOVSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.FOVSettingsStorage.dynamicFOVEnabled (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage - **INHERITS** -> account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ServerSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.ServerSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage - **INHERITS** -> account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MarkersSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MarkersSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **INHERITS** -> account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.refreshRate (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.monitor (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowSize (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.borderlessSize (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowMode (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.resolution (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_PROPERTY** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoMode (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoModeForAdapterOutputIndex (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MessengerSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MessengerSettingsStorage.clear (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MessengerSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage - **DECLARES_METHOD** -> account_helpers.settings_core.settings_storages.MessengerSettingsStorage.store (Runtime class dictionary)
- account_helpers.settings_core.settings_storages - **IMPORTS** -> weakref (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages.TimerConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- account_helpers.settings_core.settings_storages - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages - **IMPORTS** -> BigWorld (Runtime module namespace reference)