# ClientSelectableWebLinksOpener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientSelectableWebLinksOpener
- **Objects:** 17
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientSelectableWebLinksOpener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientSelectableWebLinksOpener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientSelectableObject", 
    "ClientSelectableWebLinksOpener", 
    "absolute_import", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject._getCollisionModelsPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableWebLinksOpener.ClientSelectableObject.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

## Relationships

- ClientSelectableWebLinksOpener - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableWebLinksOpener.ClientSelectableObject - **DECLARES_PROPERTY** -> ClientSelectableWebLinksOpener.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener - **DECLARES_METHOD** -> ClientSelectableWebLinksOpener.ClientSelectableWebLinksOpener.onMouseClick (Runtime class dictionary)