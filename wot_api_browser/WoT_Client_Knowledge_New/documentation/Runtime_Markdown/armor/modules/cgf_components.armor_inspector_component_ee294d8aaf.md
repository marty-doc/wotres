# cgf_components.armor_inspector_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/cgf_components.armor_inspector_component
- **Objects:** 65
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.armor_inspector_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/armor_inspector_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ArmorInspectorComponent", 
    "ArmorInspectorSystem", 
    "BigWorld", 
    "CGF", 
    "GRAPHICS", 
    "HangarVehicle", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "ISettingsCore", 
    "R", 
    "_PendingShow", 
    "_logger", 
    "absolute_import", 
    "armor_inspector", 
    "backport", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "nextTick", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ArmorInspectorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ArmorInspectorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HangarVehicleAccess", 
    "InspectorActivated", 
    "InspectorDeactivated", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_registerAttachmentsUpdates", 
    "_retryPending", 
    "_setSettings", 
    "_settingsCore", 
    "_show", 
    "_showImpl", 
    "_unregisterAttachmentsUpdates", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._clientColorSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.ArmorInspectorSystem._registerAttachmentsUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, armorInspector, gameObject, tierModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._retryPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._showImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem._unregisterAttachmentsUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, armorInspector, vehicleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.ArmorInspectorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.armor_inspector_component.GRAPHICS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Python API and Object Model

### cgf_components.armor_inspector_component.HangarVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_HangarVehicle__changeVehicleModelTransform", 
    "_HangarVehicle__onSpaceCreated", 
    "_HangarVehicle__resetVehicleModelTransform", 
    "_setStartValues", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__changeVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__onSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__resetVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### cgf_components.armor_inspector_component.HangarVehicle._setStartValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.HangarVehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.HangarVehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.HangarVehicle.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component._PendingShow

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PendingShow(vehicleID, gameObject, tierModel, showProbability, withFade)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gameObject", 
    "showProbability", 
    "tierModel", 
    "vehicleID", 
    "withFade"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### cgf_components.armor_inspector_component._PendingShow._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._PendingShow._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PendingShow object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._PendingShow._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PendingShow object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._PendingShow.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._PendingShow.showProbability

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._PendingShow.tierModel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component._PendingShow.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.armor_inspector_component._PendingShow.withFade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.armor_inspector_component.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components.armor_inspector_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

## Relationships

- cgf_components.armor_inspector_component._PendingShow - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component._PendingShow.vehicleID (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_METHOD** -> cgf_components.armor_inspector_component._PendingShow._make (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component._PendingShow.gameObject (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_METHOD** -> cgf_components.armor_inspector_component._PendingShow._replace (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component._PendingShow.tierModel (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_METHOD** -> cgf_components.armor_inspector_component._PendingShow._asdict (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component._PendingShow.withFade (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component._PendingShow.showProbability (Runtime property descriptor)
- cgf_components.armor_inspector_component - **IMPORTS** -> armor_inspector (Runtime module namespace reference)
- cgf_components.armor_inspector_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.armor_inspector_component - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- cgf_components.armor_inspector_component.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.armor_inspector_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.GRAPHICS - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.armor_inspector_component.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.init (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.armor_inspector_component.ISettingsCore.options (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.armor_inspector_component - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._registerAttachmentsUpdates (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._retryPending (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem.update (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem.onRemoved (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._show (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._showImpl (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._unregisterAttachmentsUpdates (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem.onAdded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.ArmorInspectorSystem._setSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle.onMouseClick (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__changeVehicleModelTransform (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__onSpaceCreated (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle._setStartValues (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle - **DECLARES_METHOD** -> cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__resetVehicleModelTransform (Runtime class dictionary)
- cgf_components.armor_inspector_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.armor_inspector_component - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.armor_inspector_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.armor_inspector_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)