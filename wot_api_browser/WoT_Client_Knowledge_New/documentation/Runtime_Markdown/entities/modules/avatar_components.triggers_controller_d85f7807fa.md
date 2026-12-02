# avatar_components.triggers_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.triggers_controller
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:27

## Objects

### avatar_components.triggers_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/triggers_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "TriggersController", 
    "absolute_import"
  ]
}

### avatar_components.triggers_controller.TriggersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "externalTrigger", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.triggers_controller.TriggersController.externalTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

## Relationships

- avatar_components.triggers_controller.TriggersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.triggers_controller.TriggersController - **DECLARES_METHOD** -> avatar_components.triggers_controller.TriggersController.onBecomePlayer (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController - **DECLARES_METHOD** -> avatar_components.triggers_controller.TriggersController.handleKey (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController - **DECLARES_METHOD** -> avatar_components.triggers_controller.TriggersController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController - **DECLARES_METHOD** -> avatar_components.triggers_controller.TriggersController.externalTrigger (Runtime class dictionary)
- avatar_components.triggers_controller - **IMPORTS** -> Event (Runtime module namespace reference)