# cgf_components.attack_artillery_fort_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/cgf_components.attack_artillery_fort_components
- **Objects:** 52
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.attack_artillery_fort_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/attack_artillery_fort_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ArtilleryFortColorComponent", 
    "AttackArtilleryFortColorSystem", 
    "CGF", 
    "ColorComponent", 
    "ColorSystem", 
    "ComponentProperty", 
    "EntityGOSync", 
    "GRAPHICS", 
    "GenericComponents", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "ISettingsCore", 
    "Math", 
    "absolute_import", 
    "dependency", 
    "hexARGBToRGBAFloatColor", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ArtilleryFortColorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "colorComponent", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ColorAccess", 
    "EntitySyncAccess", 
    "FortColorActivated", 
    "FortColorDeactivated", 
    "FortColorIterate", 
    "Reactions", 
    "_AttackArtilleryFortColorSystem__settingsCore", 
    "changeColor", 
    "colorSettingsChanged", 
    "handleColorComponentAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.changeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fortColor, entitySyncAccess, colorAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.colorSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.handleColorComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, fortColor, entitySyncAccess, colorAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.ColorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "color", 
    "colorParamName", 
    "domain", 
    "editorTitle", 
    "group", 
    "model"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ColorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ColorActivated", 
    "ColorIterate", 
    "ModelAccess", 
    "Reactions", 
    "handleColorComponentAdded", 
    "processingHandler", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.ColorSystem.handleColorComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorComponent, modelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.ColorSystem.processingHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorComponent, modelAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem"
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Events and Handlers

### cgf_components.attack_artillery_fort_components.ColorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.attack_artillery_fort_components.ComponentProperty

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.EntityGOSync

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### cgf_components.attack_artillery_fort_components.EntityGOSync.entity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.EntityGOSync"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### cgf_components.attack_artillery_fort_components.GRAPHICS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### cgf_components.attack_artillery_fort_components.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### cgf_components.attack_artillery_fort_components.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### cgf_components.attack_artillery_fort_components.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Graphics and Rendering

### cgf_components.attack_artillery_fort_components.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.attack_artillery_fort_components.hexARGBToRGBAFloatColor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hexColor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.attack_artillery_fort_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.attack_artillery_fort_components.ArtilleryFortColorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ColorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ColorSystem.processingHandler (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ColorSystem.update (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.colorSettingsChanged (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.update (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.changeColor (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.init (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.ISettingsCore.options (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.EntityGOSync - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.EntityGOSync - **DECLARES_PROPERTY** -> cgf_components.attack_artillery_fort_components.EntityGOSync.entity (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.GRAPHICS - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.GRAPHICS - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.GRAPHICS - **DECLARES_METHOD** -> cgf_components.attack_artillery_fort_components.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components - **IMPORTS** -> Math (Runtime module namespace reference)