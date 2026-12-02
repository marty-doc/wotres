# grinch.cgf.presents

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.presents
- **Objects:** 22
- **Updated:** 2026-12-02 11:00:11

## Objects

### grinch.cgf.presents

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/presents.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "EntityGOSync", 
    "Math", 
    "PresentCarrySystem", 
    "PresentComponent", 
    "PresentStackComponent", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "getScoreComponent", 
    "isPlayerAvatar", 
    "math_utils", 
    "presentAngleVector", 
    "registerComponent", 
    "weakref"
  ]
}

### grinch.cgf.presents.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.EntityGOSync

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components

### grinch.cgf.presents.EntityGOSync.entity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.presents.EntityGOSync"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components

### grinch.cgf.presents.PresentCarrySystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EntitySyncAccess", 
    "PresentActivated", 
    "PresentIterate", 
    "Reactions", 
    "StackActivated", 
    "TransformAccess", 
    "_PresentCarrySystem__getVehicle", 
    "_PresentCarrySystem__setPresentType", 
    "setCounter", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__setPresentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, present, isBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.presents.PresentCarrySystem.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, presents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration

### grinch.cgf.presents.PresentCarrySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.presents.PresentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bigPresent", 
    "category", 
    "editorTitle", 
    "getVehicle", 
    "present", 
    "rotationTarget", 
    "setVehicle", 
    "top", 
    "topY", 
    "topYBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.PresentComponent.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### grinch.cgf.presents.PresentComponent.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.presents.PresentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### grinch.cgf.presents.PresentStackComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "appearance", 
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.presents.getScoreComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.presents.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### grinch.cgf.presents.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch.cgf.presents.PresentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.presents.PresentComponent.getVehicle (Runtime class dictionary)
- grinch.cgf.presents.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.presents.PresentComponent.setVehicle (Runtime class dictionary)
- grinch.cgf.presents.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.presents.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.presents.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty - **DECLARES_METHOD** -> grinch.cgf.presents.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.presents.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.presents.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.presents - **IMPORTS** -> math_utils (Runtime module namespace reference)
- grinch.cgf.presents - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.presents - **IMPORTS** -> weakref (Runtime module namespace reference)
- grinch.cgf.presents.PresentStackComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.presents.EntityGOSync - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- grinch.cgf.presents.EntityGOSync - **DECLARES_PROPERTY** -> grinch.cgf.presents.EntityGOSync.entity (Runtime property descriptor)
- grinch.cgf.presents.PresentCarrySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.presents.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__getVehicle (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.presents.PresentCarrySystem.setCounter (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.presents.PresentCarrySystem.update (Runtime class dictionary)
- grinch.cgf.presents.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.presents.PresentCarrySystem._PresentCarrySystem__setPresentType (Runtime class dictionary)
- grinch.cgf.presents - **IMPORTS** -> Math (Runtime module namespace reference)