# VehicleSkillCounter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/VehicleSkillCounter
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:11

## Objects

### VehicleSkillCounter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleSkillCounter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleSkillCounter", 
    "absolute_import"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### VehicleSkillCounter.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Entities and Components, Equipment and Consumables

### VehicleSkillCounter.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### VehicleSkillCounter.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleSkillCounter.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### VehicleSkillCounter.VehicleSkillCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleSkillCounter__updateCounter", 
    "_onAvatarReady", 
    "set_counterValue"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### VehicleSkillCounter.VehicleSkillCounter._VehicleSkillCounter__updateCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### VehicleSkillCounter.VehicleSkillCounter._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### VehicleSkillCounter.VehicleSkillCounter.set_counterValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSkillCounter.VehicleSkillCounter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- VehicleSkillCounter.VehicleSkillCounter - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleSkillCounter.VehicleSkillCounter - **DECLARES_METHOD** -> VehicleSkillCounter.VehicleSkillCounter._VehicleSkillCounter__updateCounter (Runtime class dictionary)
- VehicleSkillCounter.VehicleSkillCounter - **DECLARES_METHOD** -> VehicleSkillCounter.VehicleSkillCounter._onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.VehicleSkillCounter - **DECLARES_METHOD** -> VehicleSkillCounter.VehicleSkillCounter.set_counterValue (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleSkillCounter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleSkillCounter.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleSkillCounter.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleSkillCounter.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleSkillCounter.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleSkillCounter.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleSkillCounter.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleSkillCounter.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleSkillCounter.DynamicScriptComponent._isValid (Runtime property descriptor)