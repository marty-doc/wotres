# last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components
- **Objects:** 19
- **Updated:** 2026-12-02 11:21:19

## Objects

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Camp2DActionMarkerComponent", 
    "DefaultMarkerSubType", 
    "Magnus2DActionMarkerComponent", 
    "World2DActionMarkerComponent", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_deleteMarker", 
    "_setupMarker", 
    "_updateSticky"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._updateSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_deleteMarker", 
    "_setupMarker", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent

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

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent.configReader (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._updateSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType._member_type_ (Runtime class dictionary)