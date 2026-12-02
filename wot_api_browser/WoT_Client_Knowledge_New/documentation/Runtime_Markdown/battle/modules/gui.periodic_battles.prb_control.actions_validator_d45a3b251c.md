# gui.periodic_battles.prb_control.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.periodic_battles.prb_control.actions_validator
- **Objects:** 24
- **Updated:** 2026-12-02 11:14:47

## Objects

### gui.periodic_battles.prb_control.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/periodic_battles/prb_control/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseActionsValidator", 
    "PRE_QUEUE_RESTRICTION", 
    "PrimeTimeStatus", 
    "PrimeTimeValidator", 
    "SquadPrimeTimeValidator", 
    "UNIT_RESTRICTION", 
    "UnitStateValidator", 
    "ValidationResult", 
    "_validateModeState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator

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
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.UNIT_RESTRICTION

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.UnitStateValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.UnitStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.UnitStateValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult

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

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.periodic_battles.prb_control.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### gui.periodic_battles.prb_control.actions_validator._validateModeState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controller, restrictions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Security and Validation

## Relationships

- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.SquadPrimeTimeValidator._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.UnitStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.periodic_battles.prb_control.actions_validator.UnitStateValidator - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.periodic_battles.prb_control.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)