# grinch.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.shared.events
- **Objects:** 9
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AbilityEvent", 
    "BotOwnershipEvent", 
    "CapturablePointEvent", 
    "HomebaseMarkerEvent", 
    "RageAbilityEvent", 
    "SharedEvent", 
    "StackableEquipmentUpdateEvent", 
    "TurretDeployEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.AbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.BotOwnershipEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "OWNERSHIP_STATE_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.CapturablePointEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.HomebaseMarkerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HOMEBASE_MARKER_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Battle Interface and HUD

### grinch.gui.shared.events.RageAbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.StackableEquipmentUpdateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STACKABLE_EQUIPMENT_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.shared.events.TurretDeployEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Turrets and Guns

## Relationships

- grinch.gui.shared.events.TurretDeployEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.shared.events.BotOwnershipEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.RageAbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.CapturablePointEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.HomebaseMarkerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.StackableEquipmentUpdateEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.AbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)