# tutorial.data.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.events
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ClickEvent", 
    "ClickOutsideEvent", 
    "DisableEvent", 
    "EnableEvent", 
    "EnabledChangeEvent", 
    "EscEvent", 
    "GuiEventType", 
    "HasTargetID", 
    "VisibleChangeEvent", 
    "_Event", 
    "_StateNames", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.CONST_CONTAINER"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.ClickEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.ClickOutsideEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.DisableEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.EnableEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.EnabledChangeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.EnabledChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.EnabledChangeEvent"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.EnabledChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.EnabledChangeEvent"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.EscEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.GuiEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.HasTargetID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.HasTargetID.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.HasTargetID"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.HasTargetID.setTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.HasTargetID"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.VisibleChangeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getStateName", 
    "getStateValue"
  ], 
  "bases": [
    "tutorial.data.events._Event"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.VisibleChangeEvent.getStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.VisibleChangeEvent"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events.VisibleChangeEvent.getStateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events.VisibleChangeEvent"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events._Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActionCriteria", 
    "getEventType"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

**Additional Topics:** Events and Handlers

### tutorial.data.events._Event.getActionCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events._Event"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events._Event.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.events._Event"
}

**Additional Topics:** Events and Handlers

### tutorial.data.events._StateNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ENABLED", 
    "VISIBLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers

## Relationships

- tutorial.data.events._StateNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.data.events.ClickOutsideEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.HasTargetID - **INHERITS** -> tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.events.HasTargetID - **DECLARES_METHOD** -> tutorial.data.events.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.events.HasTargetID - **DECLARES_METHOD** -> tutorial.data.events.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.events._Event - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.events._Event - **DECLARES_METHOD** -> tutorial.data.events._Event.getActionCriteria (Runtime class dictionary)
- tutorial.data.events._Event - **DECLARES_METHOD** -> tutorial.data.events._Event.getEventType (Runtime class dictionary)
- tutorial.data.events.EscEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.DisableEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER.getIterator (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER.hasValue (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER.ALL (Runtime class dictionary)
- tutorial.data.events.CONST_CONTAINER - **DECLARES_METHOD** -> tutorial.data.events.CONST_CONTAINER.hasKey (Runtime class dictionary)
- tutorial.data.events.EnableEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.GuiEventType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.events.ClickEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.EnabledChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.data.events.EnabledChangeEvent.getStateName (Runtime class dictionary)
- tutorial.data.events.EnabledChangeEvent - **DECLARES_METHOD** -> tutorial.data.events.EnabledChangeEvent.getStateValue (Runtime class dictionary)
- tutorial.data.events.VisibleChangeEvent - **INHERITS** -> tutorial.data.events._Event (Runtime class __bases__)
- tutorial.data.events.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.data.events.VisibleChangeEvent.getStateName (Runtime class dictionary)
- tutorial.data.events.VisibleChangeEvent - **DECLARES_METHOD** -> tutorial.data.events.VisibleChangeEvent.getStateValue (Runtime class dictionary)