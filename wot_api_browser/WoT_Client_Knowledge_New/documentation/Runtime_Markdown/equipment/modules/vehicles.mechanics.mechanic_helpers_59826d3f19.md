# vehicles.mechanics.mechanic_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_helpers
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Any", 
    "BigWorld", 
    "Callable", 
    "Dict", 
    "IMechanicComponentLogic", 
    "Optional", 
    "TRACKABLE_VEHICLE_MECHANICS", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VEHICLE_MECHANIC_TAGS", 
    "VehicleMechanicKey", 
    "_DYN_COMPONENTS_NAMES", 
    "absolute_import", 
    "findVehicleMechanicDynamicComponent", 
    "getMechanicFromMechanicsParams", 
    "getPlayerVehicleMechanicComponent", 
    "getVehicleDescrMechanicParams", 
    "getVehicleDescrMechanics", 
    "getVehicleMechanicComponent", 
    "getVehicleMechanicsComponents", 
    "hasVehicleDescrMechanic", 
    "hasVehicleMechanicComponent", 
    "isMechanicInMechanicsParams", 
    "isValidMechanicComponent", 
    "isVehicleMechanicComponent", 
    "viewvalues"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Vehicles

### vehicles.mechanics.mechanic_helpers.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_helpers.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Vehicles

### vehicles.mechanics.mechanic_helpers.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_helpers.Dict"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_helpers.Tuple"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_helpers.VehicleMechanicKey"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.findVehicleMechanicDynamicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dynamicComponents, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.getMechanicFromMechanicsParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicParams, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.getPlayerVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.getVehicleDescrMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.getVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.getVehicleMechanicsComponents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.hasVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.isMechanicInMechanicsParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicParams, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_helpers.isValidMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.isVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- vehicles.mechanics.mechanic_helpers.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.VehicleMechanicKey - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_helpers.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_helpers.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.mechanic_helpers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Tuple - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_helpers.Tuple._gorg (Runtime class dictionary)
- vehicles.mechanics.mechanic_helpers.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Callable - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_helpers.Callable._gorg (Runtime class dictionary)
- vehicles.mechanics.mechanic_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicles.mechanics.mechanic_helpers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- vehicles.mechanics.mechanic_helpers.Dict - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_helpers.Dict._gorg (Runtime class dictionary)