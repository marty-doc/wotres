# gui.prb_control.entities.training.legacy.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.training.legacy.actions_validator
- **Objects:** 27
- **Updated:** 2026-12-02 11:15:36

## Objects

### gui.prb_control.entities.training.legacy.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/training/legacy/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "LegacyVehicleValid", 
    "TrainingActionsValidator", 
    "TrainingIntroActionsValidator", 
    "TrainingIsLoaded", 
    "ValidationResult", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.training.legacy.actions_validator.TrainingActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult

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

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.training.legacy.actions_validator.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.training.legacy.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.TrainingActionsValidator - **INHERITS** -> gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.LegacyVehicleValid._validate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.TrainingIsLoaded._validate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)