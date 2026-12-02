# gui.prb_control.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories
- **Objects:** 9
- **Updated:** 2026-12-02 11:15:40

## Objects

### gui.prb_control.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ControlFactory", 
    "ControlFactoryComposite", 
    "LegacyFactory", 
    "PreQueueFactory", 
    "UnitFactory", 
    "composite"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity", 
    "get"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.ControlFactoryComposite.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.factories.ControlFactoryComposite.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.ControlFactoryComposite.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite"
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.factories.ControlFactoryComposite - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.get (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.clear (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.createEntry (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.createEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite - **DECLARES_METHOD** -> gui.prb_control.factories.ControlFactoryComposite.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories - **IMPORTS** -> gui.prb_control.factories.ControlFactory (Runtime module namespace reference)
- gui.prb_control.factories - **IMPORTS** -> gui.prb_control.factories.composite (Runtime module namespace reference)
- gui.prb_control.factories - **IMPORTS** -> gui.prb_control.factories.PreQueueFactory (Runtime module namespace reference)
- gui.prb_control.factories - **IMPORTS** -> gui.prb_control.factories.UnitFactory (Runtime module namespace reference)
- gui.prb_control.factories - **IMPORTS** -> gui.prb_control.factories.LegacyFactory (Runtime module namespace reference)