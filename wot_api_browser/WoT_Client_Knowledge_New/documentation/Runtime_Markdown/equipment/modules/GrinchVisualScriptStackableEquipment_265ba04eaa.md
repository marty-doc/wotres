# GrinchVisualScriptStackableEquipment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchVisualScriptStackableEquipment
- **Objects:** 21
- **Updated:** 2026-12-02 10:56:54

## Objects

### GrinchVisualScriptStackableEquipment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchVisualScriptStackableEquipment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GrinchVisualScriptEquipment", 
    "GrinchVisualScriptStackableEquipment", 
    "StackableAbilityContextClient", 
    "StackableEquipmentUpdateEvent", 
    "absolute_import", 
    "g_eventBus", 
    "vehicles"
  ]
}

### GrinchVisualScriptStackableEquipment.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchVisualScriptStackableEquipment.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_onAvatarReady", 
    "canActivate", 
    "initVSE", 
    "onDestroy", 
    "set_locked", 
    "set_state"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

**Additional Topics:** Entities and Components

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.canActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.initVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

**Additional Topics:** Damage and Destruction

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_locked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft", 
    "_maxStacksReached", 
    "_onAvatarReady", 
    "_sendStackableEquipmentEvent", 
    "initVSE", 
    "set_stacks"
  ], 
  "bases": [
    "GrinchVisualScriptEquipment.GrinchVisualScriptEquipment"
  ]
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._maxStacksReached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

**Additional Topics:** Entities and Components

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._sendStackableEquipmentEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

**Additional Topics:** Events and Handlers

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.initVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.set_stacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAbilityStacks", 
    "updateStacks"
  ], 
  "bases": [
    "visual_script_client.contexts.ability_context.AbilityContextClient"
  ]
}

**Additional Topics:** Client-Server Communication, Localization and Text

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.getAbilityStacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.StackableAbilityContextClient"
}

**Additional Topics:** Client-Server Communication, Localization and Text

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.updateStacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stacks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVisualScriptStackableEquipment.StackableAbilityContextClient"
}

**Additional Topics:** Client-Server Communication, Localization and Text

### GrinchVisualScriptStackableEquipment.StackableEquipmentUpdateEvent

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

**Additional Topics:** Events and Handlers

## Relationships

- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **INHERITS** -> GrinchVisualScriptEquipment.GrinchVisualScriptEquipment (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._onAvatarReady (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._sendStackableEquipmentEvent (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_PROPERTY** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._maxStacksReached (Runtime property descriptor)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.set_stacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.initVSE (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient - **INHERITS** -> visual_script_client.contexts.ability_context.AbilityContextClient (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.updateStacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.getAbilityStacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_locked (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment._onAvatarReady (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.initVSE (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.onDestroy (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_state (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment - **DECLARES_METHOD** -> GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.canActivate (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- GrinchVisualScriptStackableEquipment - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- GrinchVisualScriptStackableEquipment.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.StackableEquipmentUpdateEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)