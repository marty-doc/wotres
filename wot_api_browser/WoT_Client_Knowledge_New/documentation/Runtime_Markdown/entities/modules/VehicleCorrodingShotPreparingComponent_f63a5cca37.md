# VehicleCorrodingShotPreparingComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleCorrodingShotPreparingComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleCorrodingShotPreparingComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleCorrodingShotPreparingComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "VehicleCorrodingShotPreparingComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleCorrodingShotPreparingComponent.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### VehicleCorrodingShotPreparingComponent.VehicleCorrodingShotPreparingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EQUIPMENT_NAME"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- VehicleCorrodingShotPreparingComponent.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleCorrodingShotPreparingComponent.VehicleCorrodingShotPreparingComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleCorrodingShotPreparingComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)