# gui.server_events.cond_formatters.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.vehicle
- **Objects:** 13
- **Updated:** 2026-12-02 11:16:11

## Objects

### gui.server_events.cond_formatters.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EmptyMissionsFormatter", 
    "MissionsBattleConditionsFormatter", 
    "MissionsVehicleConditionsFormatter", 
    "_CustomizationFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.vehicle.MissionsVehicleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.vehicle._CustomizationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.MissionsVehicleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.vehicle.EmptyMissionsFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.vehicle._CustomizationFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.EmptyMissionsFormatter (Runtime class __bases__)