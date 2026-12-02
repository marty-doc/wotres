# gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d
- **Objects:** 23
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "MapZonesListener", 
    "MapZonesPlugin", 
    "Math", 
    "_MS_MARKER_BOUNDS", 
    "_MS_MARKER_BOUNDS_MIN_SCALE", 
    "_MS_MARKER_CULL_DISTANCE", 
    "_MS_MARKER_INNER_BOUNDS", 
    "_MS_MARKER_MIN_SCALE", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "plugins", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "_onTransformedZoneRemoved", 
    "_onZoneTransformed", 
    "_sessionProvider", 
    "startListen", 
    "stopListen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onTransformedZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onZoneTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.startListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.stopListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesPlugin__addMarkerToZone", 
    "_MapZonesPlugin__destroyMarkers", 
    "_MapZonesPlugin__removeMarkerFromZone", 
    "_MapZonesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__destroyMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._MS_MARKER_CULL_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._MS_MARKER_MIN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._logger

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.startListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.stopListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d - **IMPORTS** -> Math (Runtime module namespace reference)