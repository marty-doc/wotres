# vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/shell_calibration/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "ShellCalibrationAmmoMode", 
    "ShellCalibrationAmmoState", 
    "ShellMode", 
    "absolute_import", 
    "division"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)