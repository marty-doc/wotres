# gui.prb_control.entities.base.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.pre_queue.actions_validator
- **Objects:** 31
- **Updated:** 2026-12-02 11:15:09

## Objects

### gui.prb_control.entities.base.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentPreviewVehicleActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "InQueueValidator", 
    "PreQueueActionsValidator", 
    "TutorialActionsValidator", 
    "ValidationResult", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TutorialActionsValidator__tutorialLoader", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

## Relationships

- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.TutorialActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.InQueueValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.CurrentPreviewVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)