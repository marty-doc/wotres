# GrinchCapturePointOccupancyComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchCapturePointOccupancyComponent
- **Objects:** 7
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchCapturePointOccupancyComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchCapturePointOccupancyComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_CAPTURABLE_POINT_COMPONENT", 
    "GrinchCapturePointOccupancyComponent", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import", 
    "makeCallbackWeak", 
    "nextTick"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturePointOccupancyComponent.GRINCH_CAPTURABLE_POINT_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchCapturablePointComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "set_occupancyState"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent.set_occupancyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchCapturePointOccupancyComponent.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### GrinchCapturePointOccupancyComponent.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

## Relationships

- GrinchCapturePointOccupancyComponent.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent - **DECLARES_METHOD** -> GrinchCapturePointOccupancyComponent.GrinchCapturePointOccupancyComponent.set_occupancyState (Runtime class dictionary)