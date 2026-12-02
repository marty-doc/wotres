# gui.shared.gui_items.vehicle_mechanics.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.factories
- **Objects:** 13
- **Updated:** 2026-12-02 11:16:57

## Objects

### gui.shared.gui_items.vehicle_mechanics.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ChassisMechanicFactory", 
    "EngineMechanicFactory", 
    "GunMechanicFactory", 
    "ShellMechanicFactory", 
    "VehicleMechanicFactory", 
    "absolute_import", 
    "base_factory", 
    "chassis_mechanics", 
    "engine_mechanics", 
    "gun_mechanics", 
    "shell_mechanics", 
    "vehicle_mechanis"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory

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

### gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory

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

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMechanicsChecks", 
    "_getMechanicsParams"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.VehicleMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.ShellMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.ChassisMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.EngineMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.gun_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.GunMechanicFactory._getMechanicsParams (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.chassis_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.engine_mechanics (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics.factories.vehicle_mechanis (Runtime module namespace reference)