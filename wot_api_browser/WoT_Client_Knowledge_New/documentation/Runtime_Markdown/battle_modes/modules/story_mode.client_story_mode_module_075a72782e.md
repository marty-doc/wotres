# story_mode.client_story_mode_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.client_story_mode_module
- **Objects:** 18
- **Updated:** 2026-12-02 11:22:51

## Objects

### story_mode.client_story_mode_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/client_story_mode_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BunkerLogicComponent", 
    "BunkersSystem", 
    "CGF", 
    "ClientStoryModeModule", 
    "absolute_import", 
    "registerModule"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### story_mode.client_story_mode_module.BunkerLogicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_activateGameObject", 
    "_onBunkerDestroyed", 
    "_onVehicleFeedbackReceived", 
    "bunkerDestroyed", 
    "destroyedChild", 
    "destructibleEntityId", 
    "highlightBunker", 
    "markerDistance", 
    "resistAttackReasons", 
    "sessionProvider", 
    "startLogic", 
    "stopLogic", 
    "transitionChild"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent._activateGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObjectID, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent._onBunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.client_story_mode_module.BunkerLogicComponent._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent.bunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.client_story_mode_module.BunkerLogicComponent.destroyedChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.client_story_mode_module.BunkerLogicComponent.highlightBunker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent.startLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent.stopLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkerLogicComponent.transitionChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkerLogicComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.client_story_mode_module.BunkersSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BunkerLogicActivated", 
    "BunkerLogicDeactivated", 
    "BunkerLogicIterate", 
    "Reactions", 
    "activeBunkersDirect", 
    "findActiveBunkerDirect", 
    "findActiveBunkerLink", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### story_mode.client_story_mode_module.BunkersSystem.activeBunkersDirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerDirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### story_mode.client_story_mode_module.BunkersSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.client_story_mode_module.BunkersSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### story_mode.client_story_mode_module.ClientStoryModeModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### story_mode.client_story_mode_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- story_mode.client_story_mode_module.BunkerLogicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkerLogicComponent - **INHERITS** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.transitionChild (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.startLogic (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkerLogicComponent.destroyedChild (Runtime class dictionary)
- story_mode.client_story_mode_module.ClientStoryModeModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- story_mode.client_story_mode_module.BunkersSystem - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkersSystem.update (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerDirect (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkersSystem.activeBunkersDirect (Runtime class dictionary)
- story_mode.client_story_mode_module.BunkersSystem - **DECLARES_METHOD** -> story_mode.client_story_mode_module.BunkersSystem.findActiveBunkerLink (Runtime class dictionary)
- story_mode.client_story_mode_module - **IMPORTS** -> CGF (Runtime module namespace reference)