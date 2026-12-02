# gui.battle_control.matrix_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.matrix_factory
- **Objects:** 19
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.matrix_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/matrix_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "Math", 
    "VEHICLE_LOCATION", 
    "absolute_import", 
    "convertToLastSpottedVehicleMP", 
    "getEntityMatrix", 
    "getInputHandler", 
    "getVehicleMPAndLocation", 
    "makeArcadeCameraMatrix", 
    "makeAttachedVehicleMatrix", 
    "makeDefaultCameraMatrix", 
    "makeOwnVehicleMatrix", 
    "makePositionMP", 
    "makePostmortemCameraMatrix", 
    "makeStrategicCameraMatrix", 
    "makeVehicleEntityMP", 
    "makeVehicleEntityMPCopy", 
    "makeVehicleMPByLocation", 
    "makeVehicleTurretMatrixMP"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.matrix_factory.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.matrix_factory.VEHICLE_LOCATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.convertToLastSpottedVehicleMP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matrix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.getEntityMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entityID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.getInputHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.battle_control.matrix_factory.getVehicleMPAndLocation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID, positions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.makeArcadeCameraMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Aiming and Accuracy, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeAttachedVehicleMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.makeDefaultCameraMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeOwnVehicleMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.makePositionMP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makePostmortemCameraMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeStrategicCameraMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeVehicleEntityMP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeVehicleEntityMPCopy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.matrix_factory.makeVehicleMPByLocation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID, location, positions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.matrix_factory.makeVehicleTurretMatrixMP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

## Relationships

- gui.battle_control.matrix_factory - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.matrix_factory.VEHICLE_LOCATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.matrix_factory - **IMPORTS** -> BigWorld (Runtime module namespace reference)