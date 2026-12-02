# story_mode.cgf_components.bunkers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.cgf_components.bunkers
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:51

## Objects

### story_mode.cgf_components.bunkers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/cgf_components/bunkers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BunkerLogicComponent", 
    "BunkersSystem", 
    "CGF", 
    "Union", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent._activateGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObjectID, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent._onBunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### story_mode.cgf_components.bunkers.BunkerLogicComponent.bunkerDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent.destroyedChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent.highlightBunker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent.startLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent.stopLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkerLogicComponent.transitionChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkerLogicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.cgf_components.bunkers.BunkersSystem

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.cgf_components.bunkers.BunkersSystem.activeBunkersDirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerDirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.cgf_components.bunkers.BunkersSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.cgf_components.bunkers.BunkersSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.cgf_components.bunkers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode.cgf_components.bunkers.BunkerLogicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **INHERITS** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor (Runtime class __bases__)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.highlightBunker (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.bunkerDestroyed (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent._onBunkerDestroyed (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent._activateGameObject (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.stopLogic (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.transitionChild (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent._onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.startLogic (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkerLogicComponent - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkerLogicComponent.destroyedChild (Runtime class dictionary)
- story_mode.cgf_components.bunkers - **IMPORTS** -> CGF (Runtime module namespace reference)
- story_mode.cgf_components.bunkers.BunkersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- story_mode.cgf_components.bunkers.BunkersSystem - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkersSystem.update (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerDirect (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkersSystem.activeBunkersDirect (Runtime class dictionary)
- story_mode.cgf_components.bunkers.BunkersSystem - **DECLARES_METHOD** -> story_mode.cgf_components.bunkers.BunkersSystem.findActiveBunkerLink (Runtime class dictionary)