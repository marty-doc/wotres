# vehicle_systems.entity_components.battle_abilities_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/vehicle_systems.entity_components.battle_abilities_component
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.entity_components.battle_abilities_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/entity_components/battle_abilities_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleAbilitiesComponent", 
    "BigWorld", 
    "VehicleComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getEquipmentComp", 
    "_removeHealOverTime", 
    "_removeHealing", 
    "_removeInspire", 
    "refreshBuffEffects", 
    "set_debuff", 
    "set_healOverTime", 
    "set_healing", 
    "set_healingEffect", 
    "set_inspired", 
    "set_inspiringEffect"
  ], 
  "bases": [
    "vehicle_systems.entity_components.VehicleComponent"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._getEquipmentComp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, BigWorld Engine, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.refreshBuffEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Visual Effects, Equipment and Consumables

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_debuff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healOverTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healingEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Visual Effects, Equipment and Consumables

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspiringEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Visual Effects, Equipment and Consumables

### vehicle_systems.entity_components.battle_abilities_component.VehicleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **INHERITS** -> vehicle_systems.entity_components.VehicleComponent (Runtime class __bases__)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._getEquipmentComp (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspired (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeInspire (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_debuff (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealing (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealOverTime (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healOverTime (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspiringEffect (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healing (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healingEffect (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent - **DECLARES_METHOD** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.refreshBuffEffects (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.VehicleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.entity_components.battle_abilities_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)