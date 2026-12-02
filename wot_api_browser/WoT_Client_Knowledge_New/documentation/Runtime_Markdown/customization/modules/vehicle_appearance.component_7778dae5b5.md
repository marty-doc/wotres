# vehicle_appearance.component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_appearance.component
- **Objects:** 4
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_appearance.component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_appearance/component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "VehicleAppearanceComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicle_appearance.component.VehicleAppearanceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_appearance.component._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### vehicle_appearance.component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- vehicle_appearance.component - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_appearance.component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_appearance.component.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_appearance.component - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_appearance.component - **IMPORTS** -> CGF (Runtime module namespace reference)