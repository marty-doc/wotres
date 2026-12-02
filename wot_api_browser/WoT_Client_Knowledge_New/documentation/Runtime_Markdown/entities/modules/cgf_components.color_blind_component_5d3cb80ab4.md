# cgf_components.color_blind_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.color_blind_component
- **Objects:** 41
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.color_blind_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/color_blind_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "ChangeModelOnColorBlindComponent", 
    "ChangeModelOnColorBlindComponentSystem", 
    "ComponentProperty", 
    "GRAPHICS", 
    "GenericComponents", 
    "ISettingsCore", 
    "absolute_import", 
    "dependency", 
    "registerComponent", 
    "setModel", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "colorBlindModelPath", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ChangeModelAccess", 
    "ChangeModelActivated", 
    "ChangeModelDeactivated", 
    "ModelAccess", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_settingsCore", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, component, modelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.color_blind_component.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### cgf_components.color_blind_component.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### cgf_components.color_blind_component.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### cgf_components.color_blind_component.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering

### cgf_components.color_blind_component.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.color_blind_component.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### cgf_components.color_blind_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.color_blind_component.setModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- cgf_components.color_blind_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.color_blind_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.color_blind_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.color_blind_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.color_blind_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.update (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem - **DECLARES_METHOD** -> cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.color_blind_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.color_blind_component.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.color_blind_component.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.color_blind_component.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.color_blind_component - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.color_blind_component - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- cgf_components.color_blind_component.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.init (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.color_blind_component.ISettingsCore.options (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.color_blind_component.ISettingsCore.confirmChanges (Runtime class dictionary)