# gui.shared.gui_items.marker_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.marker_items
- **Objects:** 35
- **Updated:** 2026-12-02 11:16:47

## Objects

### gui.shared.gui_items.marker_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/marker_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "COMPONENT_MARKER_TYPE_NAMES", 
    "DEFAULT_MARKER", 
    "FLAG", 
    "MarkerBase", 
    "MarkerParamsFactory", 
    "Math", 
    "ResMgr", 
    "SoftException", 
    "_COMPONENT_MARKERS_CONFIG", 
    "absolute_import", 
    "copy", 
    "importClass", 
    "init"
  ]
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.DEFAULT_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

DEFAULT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.FLAG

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

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase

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

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase._MarkerBase__initComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, markerBitMask, entity, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.blockChangVisibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** Detection and Visibility, User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.getMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.hasFullscreenMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.hasMarker2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.hasMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** Battle Interface and HUD, User Interface

### gui.shared.gui_items.marker_items.MarkerBase.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.markerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.mask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.setEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerBase.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MARKER_DATA", 
    "_readComponent", 
    "_readComponents", 
    "_readParams", 
    "buildBitMask", 
    "getMarkerParams", 
    "readConfigs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section, componentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory.buildBitMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory.getMarkerParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.MarkerParamsFactory.readConfigs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory"
}

**Additional Topics:** User Interface, Battle Interface and HUD, Resources and Configuration

### gui.shared.gui_items.marker_items.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Battle Interface and HUD, Logging and Diagnostics

### gui.shared.gui_items.marker_items._COMPONENT_MARKERS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/component_marker_items.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Entities and Components, Battle Interface and HUD, Resources and Configuration

### gui.shared.gui_items.marker_items.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.shared.gui_items.marker_items.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

## Relationships

- gui.shared.gui_items.marker_items.MarkerParamsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponents (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponent (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory.buildBitMask (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory._readParams (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory.readConfigs (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerParamsFactory.getMarkerParams (Runtime class dictionary)
- gui.shared.gui_items.marker_items.FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.shared.gui_items.marker_items - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.gui_items.marker_items.MarkerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.setEntity (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.addComponent (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.setMatrix (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.marker_items.MarkerBase.isVisible (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.update (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.hasMinimap (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.attachGUI (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.hasMarker2D (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.getComponentByType (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.clear (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.marker_items.MarkerBase.mask (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.marker_items.MarkerBase.blockChangVisibility (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.detachGUI (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase._MarkerBase__initComponents (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.marker_items.MarkerBase.markerID (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_PROPERTY** -> gui.shared.gui_items.marker_items.MarkerBase.components (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.hasFullscreenMap (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.setVisible (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase - **DECLARES_METHOD** -> gui.shared.gui_items.marker_items.MarkerBase.getMarkerPosition (Runtime class dictionary)
- gui.shared.gui_items.marker_items.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.marker_items - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.shared.gui_items.marker_items - **IMPORTS** -> Math (Runtime module namespace reference)