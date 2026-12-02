# gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics
- **Objects:** 13
- **Updated:** 2026-12-02 11:16:58

## Objects

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_mechanics/factories/shell_mechanics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseMechanicFactory", 
    "ShellMechanicFactory", 
    "VehicleMechanicKeys", 
    "_SHELL_MODIFICATION_MECHANICS_GETTERS", 
    "_hasShellMechanics", 
    "absolute_import", 
    "getBustleFeedModifiedShells", 
    "getShellCalibrationShells", 
    "getShellParamsSwitcherModifiedShells", 
    "hasVehicleDescrMechanic", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory._getMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory._getMechanicsChecks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guiItem, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics._hasShellMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptor, shell, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.getBustleFeedModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.getShellCalibrationShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.getShellParamsSwitcherModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

## Relationships

- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.factories.base_factory.BaseMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.ShellMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory._getMechanicsChecks (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_mechanics.factories.shell_mechanics.BaseMechanicFactory._getMechanicsParams (Runtime class dictionary)