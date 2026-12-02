# gui.gift_system.hubs.dev

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.dev
- **Objects:** 4
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.dev

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/dev/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IDevMessagesPusher", 
    "SystemMessages", 
    "gifter", 
    "hub_core", 
    "messenger", 
    "relations_keeper", 
    "stamper", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.IDevMessagesPusher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.IDevMessagesPusher._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.IDevMessagesPusher"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.IDevMessagesPusher._pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.IDevMessagesPusher"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

## Relationships

- gui.gift_system.hubs.dev - **IMPORTS** -> gui.gift_system.hubs.dev.relations_keeper (Runtime module namespace reference)
- gui.gift_system.hubs.dev.IDevMessagesPusher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.gift_system.hubs.dev.hub_core (Runtime module namespace reference)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.gift_system.hubs.dev.gifter (Runtime module namespace reference)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.gift_system.hubs.dev.stamper (Runtime module namespace reference)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.gift_system.hubs.dev.messenger (Runtime module namespace reference)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)