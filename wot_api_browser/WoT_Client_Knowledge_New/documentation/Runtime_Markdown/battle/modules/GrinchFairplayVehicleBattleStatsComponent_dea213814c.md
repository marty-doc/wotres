# GrinchFairplayVehicleBattleStatsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/GrinchFairplayVehicleBattleStatsComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchFairplayVehicleBattleStatsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchFairplayVehicleBattleStatsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FairplayVehicleBattleStatsComponent", 
    "GrinchFairplayVehicleBattleStatsComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### GrinchFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent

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

### GrinchFairplayVehicleBattleStatsComponent.GrinchFairplayVehicleBattleStatsComponent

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

- GrinchFairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchFairplayVehicleBattleStatsComponent.GrinchFairplayVehicleBattleStatsComponent - **INHERITS** -> FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent (Runtime class __bases__)