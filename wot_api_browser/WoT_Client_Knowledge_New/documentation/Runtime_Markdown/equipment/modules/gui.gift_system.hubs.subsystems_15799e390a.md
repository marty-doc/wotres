# gui.gift_system.hubs.subsystems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.subsystems
- **Objects:** 12
- **Updated:** 2026-12-02 11:05:50

## Objects

### gui.gift_system.hubs.subsystems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/subsystems.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "BaseMessegesDelayer", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.subsystems.BaseHubSubsystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.subsystems.BaseHubSubsystem.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_clearMessagesQueue", 
    "_msgHandlers", 
    "_msgQueue", 
    "_processMessagesQueue", 
    "addToQueue", 
    "destroy", 
    "isMessagesEnabled", 
    "isMessagesSuspended"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer._clearMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer._processMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** Platform and System Integration, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.addToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

## Relationships

- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.subsystems.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.subsystems - **IMPORTS** -> typing (Runtime module namespace reference)