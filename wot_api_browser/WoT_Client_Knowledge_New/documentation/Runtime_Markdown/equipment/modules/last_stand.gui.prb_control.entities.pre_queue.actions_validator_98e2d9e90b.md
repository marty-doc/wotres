# last_stand.gui.prb_control.entities.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.pre_queue.actions_validator
- **Objects:** 64
- **Updated:** 2026-12-02 11:21:12

## Objects

### last_stand.gui.prb_control.entities.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IDifficultyLevelController", 
    "ILSController", 
    "LastStandActionsValidator", 
    "LastStandStateValidator", 
    "LastStandVehiclesValidator", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_LastStandVehiclesValidator__difficultyLevelCtrl", 
    "_validate", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION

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

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator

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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Security and Validation

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.g_currentVehicle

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

- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)