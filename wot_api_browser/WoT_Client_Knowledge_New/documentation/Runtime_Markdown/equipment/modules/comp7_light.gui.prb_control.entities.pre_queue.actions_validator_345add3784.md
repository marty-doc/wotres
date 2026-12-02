# comp7_light.gui.prb_control.entities.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.pre_queue.actions_validator
- **Objects:** 56
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "Comp7LightActionsValidator", 
    "Comp7LightPlayerValidator", 
    "Comp7LightPrimeTimeValidator", 
    "Comp7LightVehicleValidator", 
    "IComp7LightController", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "PrimeTimeStatus", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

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

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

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

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPlayerValidator__comp7LightController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPrimeTimeValidator__comp7LightController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightVehicleValidator__comp7LightController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Progression and Economy

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Store and Purchases

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator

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

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeStatus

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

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

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.actions_validator.g_currentVehicle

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator._createStateValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPrimeTimeValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightVehicleValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.Comp7LightPlayerValidator._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)