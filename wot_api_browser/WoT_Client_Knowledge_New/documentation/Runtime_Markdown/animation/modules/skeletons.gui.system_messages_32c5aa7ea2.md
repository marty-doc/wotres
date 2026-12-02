# skeletons.gui.system_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.system_messages
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.gui.system_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/system_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ISystemMessages"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.system_messages.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- skeletons.gui.system_messages.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.system_messages.ISystemMessages - **DECLARES_METHOD** -> skeletons.gui.system_messages.ISystemMessages.init (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages - **DECLARES_PROPERTY** -> skeletons.gui.system_messages.ISystemMessages.proto (Runtime property descriptor)
- skeletons.gui.system_messages.ISystemMessages - **DECLARES_METHOD** -> skeletons.gui.system_messages.ISystemMessages.destroy (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages - **DECLARES_METHOD** -> skeletons.gui.system_messages.ISystemMessages.pushMessage (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages - **DECLARES_METHOD** -> skeletons.gui.system_messages.ISystemMessages.pushI18nMessage (Runtime class dictionary)