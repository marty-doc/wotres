# gui.wgnc.client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.wgnc.client
- **Objects:** 6
- **Updated:** 2026-12-02 11:18:03

## Objects

### gui.wgnc.client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/client.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ClientLogic", 
    "ClosePollWindowFromPopUp", 
    "WGNC_GUI_TYPE"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgnc.client.ClientLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_seq", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.wgnc.client.ClientLogic.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actor, notID, actions, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.client.ClientLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.wgnc.client.ClosePollWindowFromPopUp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_target", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.wgnc.client.ClosePollWindowFromPopUp.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actor, notID, actions, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.client.ClosePollWindowFromPopUp"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.wgnc.client.WGNC_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.wgnc.client.ClientLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.client.ClientLogic - **DECLARES_METHOD** -> gui.wgnc.client.ClientLogic.process (Runtime class dictionary)
- gui.wgnc.client.ClosePollWindowFromPopUp - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.client.ClosePollWindowFromPopUp - **DECLARES_METHOD** -> gui.wgnc.client.ClosePollWindowFromPopUp.process (Runtime class dictionary)
- gui.wgnc.client.WGNC_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)