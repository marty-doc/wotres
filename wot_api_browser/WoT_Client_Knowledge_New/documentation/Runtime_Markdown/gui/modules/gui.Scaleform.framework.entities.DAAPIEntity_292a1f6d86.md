# gui.Scaleform.framework.entities.DAAPIEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.DAAPIEntity
- **Objects:** 12
- **Updated:** 2026-12-02 11:03:23

## Objects

### gui.Scaleform.framework.entities.DAAPIEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/DAAPIEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DAAPIEntity", 
    "EventSystemEntity", 
    "absolute_import"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isDAAPIInited", 
    "flashObject", 
    "turnDAAPIoff", 
    "turnDAAPIon"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity._isDAAPIInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.flashObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIoff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScriptSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setScript, movieClip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.flashObject (Runtime property descriptor)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity._isDAAPIInited (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIon (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIoff (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeListener (Runtime class dictionary)