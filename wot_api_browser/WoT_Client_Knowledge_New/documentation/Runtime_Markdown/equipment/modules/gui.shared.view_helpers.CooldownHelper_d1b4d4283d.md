# gui.shared.view_helpers.CooldownHelper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.view_helpers.CooldownHelper
- **Objects:** 13
- **Updated:** 2026-12-02 11:17:35

## Objects

### gui.shared.view_helpers.CooldownHelper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/view_helpers/CooldownHelper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CooldownHelper", 
    "EVENT_BUS_SCOPE", 
    "absolute_import", 
    "g_eventBus", 
    "getRequestCoolDown", 
    "operator", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers

### gui.shared.view_helpers.CooldownHelper.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.CooldownHelper.CooldownHelper"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.CooldownHelper.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.view_helpers.CooldownHelper.getRequestCoolDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scopeID, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.view_helpers.CooldownHelper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper.stop (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper.start (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper.CooldownHelper - **DECLARES_METHOD** -> gui.shared.view_helpers.CooldownHelper.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.shared.view_helpers.CooldownHelper - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.shared.view_helpers.CooldownHelper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.CooldownHelper - **IMPORTS** -> BigWorld (Runtime module namespace reference)