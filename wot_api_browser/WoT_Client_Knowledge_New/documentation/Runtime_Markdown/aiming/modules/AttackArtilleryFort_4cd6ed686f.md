# AttackArtilleryFort

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AttackArtilleryFort
- **Objects:** 47
- **Updated:** 2026-12-02 10:56:36

## Objects

### AttackArtilleryFort

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AttackArtilleryFort.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AreaOfEffect", 
    "AttackArtilleryFort", 
    "BigWorld", 
    "GRAPHICS", 
    "ISettingsCore", 
    "Math", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.AreaOfEffect._adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Timers and Scheduling

### AttackArtilleryFort.AreaOfEffect._areaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._isAreaVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._isAttackerEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._isMarkersManagerReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Battle Interface and HUD

### AttackArtilleryFort.AreaOfEffect._onMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Battle Interface and HUD

### AttackArtilleryFort.AreaOfEffect._showArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Battle Interface and HUD

### AttackArtilleryFort.AreaOfEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AreaOfEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### AttackArtilleryFort.AttackArtilleryFort

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AttackArtilleryFort__settingsCore", 
    "_direction", 
    "_showMarker", 
    "areaColor"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect"
  ]
}

**Additional Topics:** Equipment and Consumables

### AttackArtilleryFort.AttackArtilleryFort._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort"
}

**Additional Topics:** Equipment and Consumables

### AttackArtilleryFort.AttackArtilleryFort._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### AttackArtilleryFort.AttackArtilleryFort.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort"
}

**Additional Topics:** Equipment and Consumables

### AttackArtilleryFort.GRAPHICS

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

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### AttackArtilleryFort.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### AttackArtilleryFort.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AttackArtilleryFort.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- AttackArtilleryFort.AreaOfEffect - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AttackArtilleryFort.AreaOfEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_PROPERTY** -> AttackArtilleryFort.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_PROPERTY** -> AttackArtilleryFort.AreaOfEffect._direction (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._showArea (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_PROPERTY** -> AttackArtilleryFort.AreaOfEffect.areaColor (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_PROPERTY** -> AttackArtilleryFort.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._showMarker (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect - **DECLARES_METHOD** -> AttackArtilleryFort.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AttackArtilleryFort.AttackArtilleryFort - **INHERITS** -> AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- AttackArtilleryFort.AttackArtilleryFort - **DECLARES_METHOD** -> AttackArtilleryFort.AttackArtilleryFort._showMarker (Runtime class dictionary)
- AttackArtilleryFort.AttackArtilleryFort - **DECLARES_PROPERTY** -> AttackArtilleryFort.AttackArtilleryFort._direction (Runtime property descriptor)
- AttackArtilleryFort.AttackArtilleryFort - **DECLARES_PROPERTY** -> AttackArtilleryFort.AttackArtilleryFort.areaColor (Runtime property descriptor)
- AttackArtilleryFort - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AttackArtilleryFort.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.clearStorages (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_PROPERTY** -> AttackArtilleryFort.ISettingsCore.isReady (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.revertSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.applySetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.fini (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.applyStorages (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_PROPERTY** -> AttackArtilleryFort.ISettingsCore.interfaceScale (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.packSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.clear (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_PROPERTY** -> AttackArtilleryFort.ISettingsCore.serverSettings (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.init (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.previewSetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.getSetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_PROPERTY** -> AttackArtilleryFort.ISettingsCore.storages (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore - **DECLARES_PROPERTY** -> AttackArtilleryFort.ISettingsCore.options (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.applySettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore - **DECLARES_METHOD** -> AttackArtilleryFort.ISettingsCore.confirmChanges (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AttackArtilleryFort.GRAPHICS - **DECLARES_METHOD** -> AttackArtilleryFort.GRAPHICS.getColorSettings (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS - **DECLARES_METHOD** -> AttackArtilleryFort.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS - **DECLARES_METHOD** -> AttackArtilleryFort.GRAPHICS.getScreenConstants (Runtime class dictionary)
- AttackArtilleryFort - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AttackArtilleryFort - **IMPORTS** -> Math (Runtime module namespace reference)