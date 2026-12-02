# last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:21

## Objects

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BotSpawnNotificationMarkerComponent", 
    "CampMinimapMarkerComponent", 
    "LSStaticDeathZoneMinimapMarkerComponent", 
    "MINIMAP_SCALE_TYPES", 
    "MagnusMinimapMarkerComponent", 
    "MarkerType", 
    "MinimapMarkerComponent", 
    "SoundGroups", 
    "StaticDeathZoneMinimapMarkerComponent", 
    "absolute_import", 
    "settings"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ANIMATION_NAME", 
    "_GUI_PROPS_NAME", 
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createMarker", 
    "_setupMarker", 
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_MINIMAP_1M_IN_PX", 
    "_getSize", 
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MINIMAP_SCALE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType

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

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent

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

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getPolygon", 
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MINIMAP_SCALE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent.bcMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)