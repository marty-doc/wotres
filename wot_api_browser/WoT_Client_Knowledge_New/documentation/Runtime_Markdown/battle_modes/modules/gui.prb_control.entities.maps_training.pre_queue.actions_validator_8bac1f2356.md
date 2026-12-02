# gui.prb_control.entities.maps_training.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.maps_training.pre_queue.actions_validator
- **Objects:** 58
- **Updated:** 2026-12-02 11:15:27

## Objects

### gui.prb_control.entities.maps_training.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/maps_training/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IMapsTrainingController", 
    "MapsTrainingActionsValidator", 
    "MapsTrainingValidator", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "dependency", 
    "g_currentPreviewVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator"
}

**Additional Topics:** User Interface, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### gui.prb_control.entities.maps_training.pre_queue.actions_validator.g_currentPreviewVehicle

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

**Additional Topics:** User Interface, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.reset (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.MapsTrainingValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)