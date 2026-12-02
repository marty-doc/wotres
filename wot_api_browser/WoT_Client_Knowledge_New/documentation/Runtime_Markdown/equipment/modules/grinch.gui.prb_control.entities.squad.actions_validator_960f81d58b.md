# grinch.gui.prb_control.entities.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.squad.actions_validator
- **Objects:** 55
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EVENT", 
    "BalancedSquadSlotsValidator", 
    "CommanderValidator", 
    "GRINCH_UNIT_RESTRICTION", 
    "GrinchRoleValidator", 
    "GrinchSquadActionsValidator", 
    "GrinchSquadStateValidator", 
    "GrinchSquadVehiclesValidator", 
    "IGrinchController", 
    "PLATOON_RESTRICTED_VEHICLE_TAGS", 
    "SquadActionsValidator", 
    "SquadPrimeTimeValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getRestrictedVehicleClassTag"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GRINCH_UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ROLE_FULL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.UNIT_RESTRICTION", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_validator.SquadRestrictionsVehiclesValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchSquadStateValidator__grinchCtrl", 
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isValidMode"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator._isValidMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.actions_validator.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.actions_validator.getRestrictedVehicleClassTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadPrimeTimeValidator._getController (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadVehiclesValidator._isValidMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.BalancedSquadSlotsValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator - **INHERITS** -> gui.prb_control.entities.random.squad.actions_validator.SquadRestrictionsVehiclesValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchRoleValidator._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GRINCH_UNIT_RESTRICTION - **INHERITS** -> gui.prb_control.settings.UNIT_RESTRICTION (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.GRINCH_UNIT_RESTRICTION - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator - **INHERITS** -> gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadStateValidator._getController (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.GrinchSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)