# collector_vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/collector_vehicle
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:59

## Objects

### collector_vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/collector_vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CollectorVehicleConfig", 
    "CollectorVehicleConsts", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### collector_vehicle.CollectorVehicleConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CollectorVehicleConfig__config", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Vehicles

### collector_vehicle.CollectorVehicleConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "collector_vehicle.CollectorVehicleConfig"
}

**Additional Topics:** Resources and Configuration, Vehicles

### collector_vehicle.CollectorVehicleConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

## Relationships

- collector_vehicle.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collector_vehicle.CollectorVehicleConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collector_vehicle.CollectorVehicleConfig - **DECLARES_PROPERTY** -> collector_vehicle.CollectorVehicleConfig.isEnabled (Runtime property descriptor)