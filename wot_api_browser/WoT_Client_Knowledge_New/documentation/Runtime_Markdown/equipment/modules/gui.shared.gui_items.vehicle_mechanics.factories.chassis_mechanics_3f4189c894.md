# gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics
- **Objects:** 9
- **Updated:** 2026-12-02 11:16:57

## Objects

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/chassis_mechanics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ChassisMechanicFactory", 
    "VehicleMechanicKey", 
    "_CHASSIS_MECHANICS", 
    "absolute_import", 
    "g_paramsCache"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams", 
    "getMechanics"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMechanicsChecks"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey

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

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)