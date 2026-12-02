# gui.Scaleform.daapi.view.battle.shared.component_marker.markers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.component_marker.markers
- **Objects:** 80
- **Updated:** 2026-12-02 11:00:44

## Objects

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AnimationSequenceMarkerComponent", 
    "AreaMarker", 
    "ComponentBitMask", 
    "DirectionIndicatorMarkerComponent", 
    "FullscreenMapComponent", 
    "INVALID_TARGET_ID", 
    "MarkerBase", 
    "MinimapMarkerComponent", 
    "SequenceIDGenerator", 
    "TerrainMarkerComponent", 
    "World2DMarkerComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AnimationSequenceMarkerComponent__onSequenceLoaded", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "areaRadius", 
    "disappearingRadius", 
    "getDistanceToArea", 
    "reverseDisappearing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.areaRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.disappearingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.getDistanceToArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observableVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.reverseDisappearing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.ComponentBitMask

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_DIRECT_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_SWF", 
    "_DirectionIndicatorMarkerComponent__currentShape", 
    "_DirectionIndicatorMarkerComponent__onSettingsChanged", 
    "_DirectionIndicatorMarkerComponent__updateVisibility", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "COMPONENT_CLASS", 
    "_MarkerBase__initComponents", 
    "_idGen", 
    "addComponent", 
    "attachGUI", 
    "blockChangVisibility", 
    "clear", 
    "components", 
    "detachGUI", 
    "getComponentByType", 
    "getMarkerPosition", 
    "hasFullscreenMap", 
    "hasMarker2D", 
    "hasMinimap", 
    "isEmpty", 
    "isVisible", 
    "markerID", 
    "mask", 
    "setEntity", 
    "setMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase._MarkerBase__initComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, markerBitMask, entity, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.blockChangVisibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasFullscreenMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMarker2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.markerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.mask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DEF_COLOR", 
    "DEF_DIRECTION", 
    "DEF_SIZE", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_METERS_STRING", 
    "_createMarker", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "guiMarkerType", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers._logger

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.addComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMarker2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.mask (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.blockChangVisibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase._MarkerBase__initComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.markerID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasFullscreenMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.disappearingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.areaRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.reverseDisappearing (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.getDistanceToArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent.maskType (Runtime property descriptor)