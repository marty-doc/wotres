# battle_royale.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.shared.events
- **Objects:** 5
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AirDropEvent", 
    "DeathZoneEvent", 
    "HasCtxEvent", 
    "LootEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.events.AirDropEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.events.DeathZoneEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "UPDATE_DEATH_ZONE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Maps and Environment

### battle_royale.gui.shared.events.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.events.LootEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LOOT_PICKED_UP"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- battle_royale.gui.shared.events.AirDropEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.DeathZoneEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.LootEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)