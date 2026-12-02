# frameworks.wulf.view.command

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.view.command
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:59

## Objects

### frameworks.wulf.view.command

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/view/command.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Command", 
    "Event", 
    "PyObjectCommand", 
    "PyObjectEntity", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.Command

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Command__event", 
    "_cNotify", 
    "_unbind", 
    "execute", 
    "name"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.Command._cNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.Command"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.command.Command._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.Command"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.Command.execute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.Command"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.Command.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.Command"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.command.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.Event"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.command.PyObjectCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "execute", 
    "name"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.PyObjectCommand.execute

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

execute(self: _wulf.PyObjectCommand, args: BW::ScriptDict = {}) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectCommand"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.PyObjectCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.PyObjectCommand"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.command.PyObjectEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.command.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.command.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

## Relationships

- frameworks.wulf.view.command.Command - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.command.Command - **DECLARES_PROPERTY** -> frameworks.wulf.view.command.Command.name (Runtime property descriptor)
- frameworks.wulf.view.command.Command - **DECLARES_METHOD** -> frameworks.wulf.view.command.Command.execute (Runtime class dictionary)
- frameworks.wulf.view.command.Command - **DECLARES_METHOD** -> frameworks.wulf.view.command.Command._cNotify (Runtime class dictionary)
- frameworks.wulf.view.command.Command - **DECLARES_METHOD** -> frameworks.wulf.view.command.Command._unbind (Runtime class dictionary)
- frameworks.wulf.view.command.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- frameworks.wulf.view.command.Event - **DECLARES_METHOD** -> frameworks.wulf.view.command.Event.clear (Runtime class dictionary)
- frameworks.wulf.view.command - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.view.command.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.view.command.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectCommand - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.command.PyObjectCommand - **DECLARES_METHOD** -> frameworks.wulf.view.command.PyObjectCommand.execute (Runtime class dictionary)
- frameworks.wulf.view.command.PyObjectCommand - **DECLARES_PROPERTY** -> frameworks.wulf.view.command.PyObjectCommand.name (Runtime property descriptor)