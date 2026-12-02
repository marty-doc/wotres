# LSFairplayVehicleBattleStatsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/LSFairplayVehicleBattleStatsComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSFairplayVehicleBattleStatsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSFairplayVehicleBattleStatsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FairplayVehicleBattleStatsComponent", 
    "LSFairplayVehicleBattleStatsComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSFairplayVehicleBattleStatsComponent.LSFairplayVehicleBattleStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSFairplayVehicleBattleStatsComponent.LSFairplayVehicleBattleStatsComponent - **INHERITS** -> FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent (Runtime class __bases__)
- LSFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)