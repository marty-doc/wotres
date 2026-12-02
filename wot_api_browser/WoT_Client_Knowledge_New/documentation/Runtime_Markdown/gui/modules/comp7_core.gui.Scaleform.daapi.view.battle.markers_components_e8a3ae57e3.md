# comp7_core.gui.Scaleform.daapi.view.battle.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.Scaleform.daapi.view.battle.markers_components
- **Objects:** 17
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "INVALID_TARGET_ID", 
    "IlluminationFlareMinimapMarker", 
    "MinimapMarkerComponent", 
    "absolute_import", 
    "division", 
    "vehicles"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_equipment", 
    "_setRadius", 
    "_updateRadius"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._setRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent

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

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent"
}

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.markers_components - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._createMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._deleteMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._setRadius (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._updateRadius (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._equipment (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.destroy (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.stopCallback (Runtime class dictionary)