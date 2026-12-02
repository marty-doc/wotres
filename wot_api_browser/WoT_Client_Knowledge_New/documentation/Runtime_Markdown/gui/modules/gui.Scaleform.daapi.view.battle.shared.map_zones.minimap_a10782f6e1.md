# gui.Scaleform.daapi.view.battle.shared.map_zones.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.map_zones.minimap
- **Objects:** 27
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_MINIMAP_CONSTS", 
    "MapZonesEntriesPlugin", 
    "MapZonesListener", 
    "MinimapLayerType", 
    "_layerTypesMapping", 
    "_logger", 
    "absolute_import", 
    "common", 
    "logging", 
    "settings", 
    "unicodeToStr", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.BATTLE_MINIMAP_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MODE_ATTENTION_TO", 
    "MODE_GOING_THERE", 
    "SCENARIO_EVENT_ALERT", 
    "SCENARIO_EVENT_EFFECT", 
    "SET_POINT_NUMBER", 
    "SET_STATE", 
    "STATE_ACTIVE", 
    "STATE_ATTACK", 
    "STATE_DEFAULT", 
    "STATE_IDLE", 
    "STATE_NOT_ACTIVE", 
    "STATE_REPLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesEntriesPlugin__addMarkerToZone", 
    "_MapZonesEntriesPlugin__addTransromedZone", 
    "_MapZonesEntriesPlugin__removeMarkerFromZone", 
    "_MapZonesEntriesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "_onTransformedZoneRemoved", 
    "_onZoneTransformed", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onTransformedZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onZoneTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onTransformedZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onZoneTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.startListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.stopListen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MinimapLayerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALERT", 
    "ALL", 
    "BASE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap._logger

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.unicodeToStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.BATTLE_MINIMAP_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MinimapLayerType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.startListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.stopListen (Runtime class dictionary)