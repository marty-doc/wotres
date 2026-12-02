# gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta
- **Objects:** 9
- **Updated:** 2026-12-02 11:03:24

## Objects

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIModuleMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseDAAPIModuleMeta", 
    "DAAPIEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_disposeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_populateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity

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

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity._isDAAPIInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.flashObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity"
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIoff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isScriptSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setScript, movieClip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

## Relationships

- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.flashObject (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity._isDAAPIInited (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIon (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIoff (Runtime class dictionary)