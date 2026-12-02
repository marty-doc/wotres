# gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components
- **Objects:** 68
- **Updated:** 2026-12-02 11:00:43

## Objects

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseMinimapMarkerComponent", 
    "ComponentBitMask", 
    "MarkerType", 
    "PveAnimatedFlagMarkerComponent", 
    "PveAttackDirectionComponent", 
    "PveAttackDirectionFullscreenMapComponent", 
    "PveAttackDirectionMinimapComponent", 
    "PveFlagFullscreenMapComponent", 
    "PveFlagLocationMarkerComponent", 
    "PveFlagMinimapComponent", 
    "PveFlagVehicleMarkerComponent", 
    "PveTargetFlagFullscreenMapComponent", 
    "PveTargetFlagMinimapComponent", 
    "ResMgr", 
    "World2DActionMarkerComponent", 
    "World2DLocationMarkerComponent", 
    "absolute_import", 
    "getIntegralFormat"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_getPlugin", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.ComponentBitMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupMarker", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupMarker", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupMarker", 
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupMarker", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_deleteMarker", 
    "_getVehicleMarker", 
    "_insertSymbol", 
    "_removeSymbol", 
    "_setupMarker", 
    "_updateDistance", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._getVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._insertSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._removeSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._updateDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MARKER_BOUNDS", 
    "MARKER_BOUND_MIN_SCALE", 
    "MARKER_CULL_DISTANCE", 
    "MARKER_INNER_BOUNDS", 
    "MARKER_MIN_SCALE", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BOOST_START", 
    "BOUNDS", 
    "BOUNDS_MIN_SCALE", 
    "CULL_DISTANCE", 
    "DISTANCE_FOR_MIN_Y_OFFSET", 
    "INNER_BOUNDS", 
    "MAX_Y_BOOST", 
    "MAX_Y_OFFSET", 
    "MIN_SCALE", 
    "MIN_Y_OFFSET", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.getIntegralFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._removeSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._insertSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._updateDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._getVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)