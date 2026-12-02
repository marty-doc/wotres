# vehicle_systems.components.vehicle_variable_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.vehicle_variable_storage
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.components.vehicle_variable_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/vehicle_variable_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "TankPartIndexes", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_INDICES", 
    "VariableStorageComponent", 
    "VehicleGunVars", 
    "VehicleRootVars", 
    "_logger", 
    "absolute_import", 
    "createForRoot", 
    "enum", 
    "getVariableValuesForGun", 
    "logging", 
    "typing", 
    "update"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_variable_storage.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.TankPartIndexes"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.getVarVal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.modify

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VehicleGunVars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GUN_CALIBER", 
    "GUN_LENGTH", 
    "MUZZLE_BRAKE", 
    "TIME_BETWEEN_SHOTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VehicleGunVars._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VehicleGunVars"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VehicleRootVars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MAX_HEALTH", 
    "TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.VehicleRootVars._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_variable_storage.VehicleRootVars"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### vehicle_systems.components.vehicle_variable_storage.createForRoot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.getVariableValuesForGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_variable_storage.update

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (go, varName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.vehicle_variable_storage - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage.VehicleRootVars - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VehicleRootVars - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_variable_storage.VehicleRootVars._member_type_ (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage - **IMPORTS** -> enum (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_variable_storage.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage.VehicleGunVars - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.VehicleGunVars - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_variable_storage.VehicleGunVars._member_type_ (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_variable_storage.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_variable_storage.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_variable_storage.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.vehicle_variable_storage - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.components.vehicle_variable_storage - **IMPORTS** -> Math (Runtime module namespace reference)