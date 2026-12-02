# last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins
- **Objects:** 12
- **Updated:** 2026-12-02 11:21:19

## Objects

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/equipment_plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EquipmentsMarkerPlugin", 
    "LSEquipmentsMarkerPlugin", 
    "absolute_import", 
    "settings"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EquipmentsMarkerPlugin__callbackIDs", 
    "_EquipmentsMarkerPlugin__clearCallback", 
    "_EquipmentsMarkerPlugin__defaultPostfix", 
    "_EquipmentsMarkerPlugin__finishTime", 
    "_EquipmentsMarkerPlugin__handleCallback", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerHide", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerShown", 
    "_EquipmentsMarkerPlugin__setCallback", 
    "_getMarkerLinkage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, markerID, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._getMarkerLinkage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT_MARKER_LINKAGE", 
    "LS_MARKERS", 
    "_getMarkerLinkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin._getMarkerLinkage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin"
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.start (Runtime class dictionary)