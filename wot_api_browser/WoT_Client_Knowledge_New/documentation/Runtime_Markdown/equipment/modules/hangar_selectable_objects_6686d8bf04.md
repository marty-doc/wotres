# hangar_selectable_objects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/hangar_selectable_objects
- **Objects:** 23
- **Updated:** 2026-12-02 11:18:08

## Objects

### hangar_selectable_objects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/hangar_selectable_objects/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HangarSelectableLogic", 
    "ISelectableLogicCallback", 
    "ISelectableObject", 
    "absolute_import", 
    "base_selectable_logic", 
    "hangar_selectable_logic", 
    "interfaces"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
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
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.HangarSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.HangarSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.HangarSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.HangarSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.HangarSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.HangarSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.ISelectableLogicCallback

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

### hangar_selectable_objects.ISelectableLogicCallback.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.ISelectableLogicCallback.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.ISelectableObject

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

### hangar_selectable_objects.ISelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.ISelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.ISelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.ISelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.ISelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.ISelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

## Relationships

- hangar_selectable_objects - **IMPORTS** -> hangar_selectable_objects.base_selectable_logic (Runtime module namespace reference)
- hangar_selectable_objects - **IMPORTS** -> hangar_selectable_objects.interfaces (Runtime module namespace reference)
- hangar_selectable_objects - **IMPORTS** -> hangar_selectable_objects.hangar_selectable_logic (Runtime module namespace reference)
- hangar_selectable_objects.ISelectableLogicCallback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableLogicCallback.onHighlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableLogicCallback.onFade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.ISelectableObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableObject.onMouseClick (Runtime class dictionary)
- hangar_selectable_objects.ISelectableObject - **DECLARES_PROPERTY** -> hangar_selectable_objects.ISelectableObject.enabled (Runtime property descriptor)
- hangar_selectable_objects.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableObject.setEnable (Runtime class dictionary)
- hangar_selectable_objects.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableObject.onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableObject.onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.ISelectableObject.setHighlight (Runtime class dictionary)