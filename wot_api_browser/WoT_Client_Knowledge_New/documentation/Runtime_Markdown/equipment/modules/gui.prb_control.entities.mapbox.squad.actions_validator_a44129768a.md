# gui.prb_control.entities.mapbox.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.squad.actions_validator
- **Objects:** 60
- **Updated:** 2026-12-02 11:15:26

## Objects

### gui.prb_control.entities.mapbox.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BalancedSquadVehiclesValidator", 
    "CommanderValidator", 
    "IMapboxController", 
    "MapboxSquadActionsValidator", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadRestrictionsVehiclesValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitStateValidator", 
    "ValidationResult", 
    "_MapboxStateValidator", 
    "_UnitSlotsValidator", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite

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

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.actions_validator.PrimeTimeStatus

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

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.actions_validator.UNIT_RESTRICTION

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

### gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator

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

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult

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

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator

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

### gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator"
}

**Additional Topics:** User Interface, Security and Validation

## Relationships

- gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitStateValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator._MapboxStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.MapboxSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.SquadRestrictionsVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.actions_validator.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.BalancedSquadVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.UnitStateValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)