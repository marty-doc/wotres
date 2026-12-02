# VehicleAchievementsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleAchievementsComponent
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:08

## Objects

### VehicleAchievementsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

in_battle_achievements/scripts/client/VehicleAchievementsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "ID2NAME", 
    "VehicleAchievementsComponent", 
    "absolute_import", 
    "logger", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### VehicleAchievementsComponent.VehicleAchievementsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setSlice_achievements"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### VehicleAchievementsComponent.VehicleAchievementsComponent.setSlice_achievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAchievementsComponent.VehicleAchievementsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### VehicleAchievementsComponent.logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

## Relationships

- VehicleAchievementsComponent.VehicleAchievementsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleAchievementsComponent.VehicleAchievementsComponent - **DECLARES_METHOD** -> VehicleAchievementsComponent.VehicleAchievementsComponent.setSlice_achievements (Runtime class dictionary)
- VehicleAchievementsComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VehicleAchievementsComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- VehicleAchievementsComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)