# gui.hangar_cameras.hangar_camera_settings_listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.hangar_camera_settings_listener
- **Objects:** 35
- **Updated:** 2026-12-02 11:05:56

## Objects

### gui.hangar_cameras.hangar_camera_settings_listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BoundMethodWeakref", 
    "HangarCameraSettingsListener", 
    "HangarSpaceListener", 
    "ISettingsCore", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.BoundMethodWeakref

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_HangarCameraSettingsListener__onSettingsChanged", 
    "_activate", 
    "_deactivate", 
    "destroy", 
    "registerSettingHandler", 
    "settingsCore", 
    "unregisterSettingsHandler"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.registerSettingHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.unregisterSettingsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_activate", 
    "_deactivate", 
    "destroy", 
    "hangarSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

## Relationships

- gui.hangar_cameras.hangar_camera_settings_listener - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **INHERITS** -> gui.hangar_cameras.hangar_space_listener.HangarSpaceListener (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.registerSettingHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.unregisterSettingsHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.BoundMethodWeakref - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.confirmChanges (Runtime class dictionary)