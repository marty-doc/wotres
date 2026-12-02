# gui.impl.lobby.hangar.base.hangar_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.base.hangar_interfaces
- **Objects:** 15
- **Updated:** 2026-12-02 11:12:05

## Objects

### gui.impl.lobby.hangar.base.hangar_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/base/hangar_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IAccountStyles", 
    "IVehicleFilter", 
    "RequestCriteria", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.conditions (Runtime property descriptor)