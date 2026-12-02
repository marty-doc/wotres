# gui.prb_control.entities.base.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.actions_validator
- **Objects:** 52
- **Updated:** 2026-12-02 11:15:05

## Objects

### gui.prb_control.entities.base.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "CurrentPreviewVehicleActionsValidator", 
    "CurrentVehicleActionsValidator", 
    "IActionsValidator", 
    "ITutorialLoader", 
    "LobbyStateFlags", 
    "NotSupportedActionsValidator", 
    "PREBATTLE_RESTRICTION", 
    "SoftException", 
    "TutorialActionsValidator", 
    "ValidationResult", 
    "VehicleActionsValidator", 
    "_logger", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator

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

### gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator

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

### gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.actions_validator.IActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.IActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.IActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.hintsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.isTutorialStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.refuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.run

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorialID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ITutorialLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.base.actions_validator.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.actions_validator.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.actions_validator.TutorialActionsValidator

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.actions_validator.TutorialActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.TutorialActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult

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

### gui.prb_control.entities.base.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "validateVehicle", 
    "validateVehicleBool"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.VehicleActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicleBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.actions_validator.VehicleActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.actions_validator._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.actions_validator.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.actions_validator.g_currentVehicle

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

## Relationships

- gui.prb_control.entities.base.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator.IActionsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.IActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.IActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.refuse (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.gui (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.stop (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.fini (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.init (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.run (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ITutorialLoader - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.CurrentVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.NotSupportedActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.TutorialActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.TutorialActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.TutorialActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.actions_validator - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.VehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.VehicleActionsValidator.validateVehicleBool (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.CurrentPreviewVehicleActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)