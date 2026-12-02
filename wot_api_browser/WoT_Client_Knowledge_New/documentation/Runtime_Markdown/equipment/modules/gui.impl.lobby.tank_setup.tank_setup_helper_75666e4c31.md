# gui.impl.lobby.tank_setup.tank_setup_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.tank_setup_helper
- **Objects:** 74
- **Updated:** 2026-12-02 11:13:36

## Objects

### gui.impl.lobby.tank_setup.tank_setup_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AsyncReturn", 
    "MEASURE_UNITS", 
    "MechanicState", 
    "MechanicsEnum", 
    "NONE_ID", 
    "ParamValueModel", 
    "ShellMechanicColumnConfigModel", 
    "ShellMechanicState", 
    "ShellMechanicSubtypesModel", 
    "ShellSpecificationModel", 
    "SlotCategories", 
    "TankSetupAsyncCommandLock", 
    "VEHICLE_MECHANICS_GUI_MAP", 
    "VehicleMechanicModel", 
    "_CATEGORY_MASK", 
    "_MECHANIC_STATES", 
    "_MECHANIC_SUBTYPE_TO_STATE", 
    "_logger", 
    "await_callback", 
    "clearLastSlotAction", 
    "createShellMechanicsModels", 
    "createShellMechanicsSubtypesModel", 
    "createShellSpecificationModel", 
    "fillVehicleMechanicModel", 
    "fillViewModelsArray", 
    "formatParameter", 
    "getCategoriesMask", 
    "i18n", 
    "logging", 
    "playSlotActionSound", 
    "setLastSlotAction", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "OFF", 
    "ON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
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
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "UNKNOWN", 
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getMechanic", 
    "getState", 
    "getValue", 
    "setMechanic", 
    "setState", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getState", 
    "getSubtype", 
    "getWithRichTooltip", 
    "getWithTextLabel", 
    "setState", 
    "setSubtype", 
    "setWithRichTooltip", 
    "setWithTextLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithRichTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithTextLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Localization and Text

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithRichTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithTextLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Localization and Text

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState"
}

**Additional Topics:** Ballistics and Shells, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getColumnConfigs", 
    "getColumnConfigsType", 
    "getMechanic", 
    "setColumnConfigs", 
    "setMechanic"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setColumnConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getMetricValue", 
    "getParamName", 
    "getValues", 
    "getValuesType", 
    "setMetricValue", 
    "setParamName", 
    "setValues"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getMetricValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Statistics and Analytics, Ballistics and Shells, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValuesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setMetricValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Statistics and Analytics, Ballistics and Shells, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_SPECIAL_PRIORITY", 
    "_initialize", 
    "getHasVideo", 
    "getName", 
    "getPriority", 
    "getRank", 
    "setHasVideo", 
    "setName", 
    "setPriority", 
    "setRank"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setHasVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.clearLastSlotAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsModels

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellMechanicsSubtypesModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.createShellSpecificationModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, parameters, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.fillVehicleMechanicModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicModel, mechanicItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.tank_setup_helper.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.formatParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.getCategoriesMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (categories)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.playSlotActionSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setupName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.setLastSlotAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.tank_setup_helper.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.tank_setup_helper.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getPriority (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setRank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getRank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setHasVideo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.setPriority (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getHasVideo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.VehicleMechanicModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ParamValueModel.setState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setMetricValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValues (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getParamName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.setParamName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getMetricValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellSpecificationModel.getValuesType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getColumnConfigsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setColumnConfigs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.getMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicSubtypesModel.setMechanic (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithRichTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithTextLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getSubtype (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setWithRichTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.getWithTextLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setSubtype (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.ShellMechanicColumnConfigModel.setState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.MechanicState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.tank_setup_helper.MechanicsEnum._member_type_ (Runtime class dictionary)