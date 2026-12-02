# hangar_selectable_objects.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/hangar_selectable_objects.interfaces
- **Objects:** 20
- **Updated:** 2026-12-02 11:18:08

## Objects

### hangar_selectable_objects.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/hangar_selectable_objects/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ISelectableLogic", 
    "ISelectableLogicCallback", 
    "ISelectableObject"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogicCallback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onFade3DEntity", 
    "onHighlight3DEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableLogicCallback.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.interfaces.ISelectableLogicCallback.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.interfaces.ISelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "enabled", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.interfaces.ISelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.interfaces.ISelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.interfaces.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

## Relationships

- hangar_selectable_objects.interfaces.ISelectableLogicCallback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.interfaces.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogicCallback.onHighlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogicCallback.onFade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableObject.onMouseClick (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_PROPERTY** -> hangar_selectable_objects.interfaces.ISelectableObject.enabled (Runtime property descriptor)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableObject.setEnable (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableObject.onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableObject.onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.interfaces.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.interfaces.ISelectableObject.setHighlight (Runtime class dictionary)