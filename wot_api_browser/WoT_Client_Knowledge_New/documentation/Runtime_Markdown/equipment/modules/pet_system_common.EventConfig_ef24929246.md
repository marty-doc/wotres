# pet_system_common.EventConfig

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pet_system_common.EventConfig
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:27

## Objects

### pet_system_common.EventConfig

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/pet_system_common/EventConfig.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EventConfig", 
    "absolute_import", 
    "eventTypes", 
    "pc", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.EventConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getEventById", 
    "getEventRewardID", 
    "getEventType", 
    "getEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.EventConfig.getEventById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.EventConfig.EventConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.EventConfig.getEventRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.EventConfig.EventConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Progression and Economy, Resources and Configuration

### pet_system_common.EventConfig.EventConfig.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.EventConfig.EventConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.EventConfig.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.EventConfig.EventConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.eventTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASIC", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.EventConfig.pc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CONFIG_NAME", 
    "EVENT", 
    "EVENTS", 
    "EVENT_ID", 
    "EVENT_REWARD", 
    "EVENT_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

## Relationships

- pet_system_common.EventConfig.pc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig.eventTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig - **IMPORTS** -> typing (Runtime module namespace reference)
- pet_system_common.EventConfig.EventConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig.EventConfig - **DECLARES_METHOD** -> pet_system_common.EventConfig.EventConfig.getEventById (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig - **DECLARES_METHOD** -> pet_system_common.EventConfig.EventConfig.getEventType (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig - **DECLARES_METHOD** -> pet_system_common.EventConfig.EventConfig.getEventRewardID (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig - **DECLARES_METHOD** -> pet_system_common.EventConfig.EventConfig.getEvents (Runtime class dictionary)