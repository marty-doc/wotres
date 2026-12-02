# last_stand.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.pre_queue.entity
- **Objects:** 127
- **Updated:** 2026-12-02 11:21:12

## Objects

### last_stand.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "DifficultyLevel", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "LOG_DEBUG", 
    "LastStandActionsValidator", 
    "LastStandBattleScheduler", 
    "LastStandEntity", 
    "LastStandEntryPoint", 
    "LastStandQueueCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SelectResult", 
    "VehiclesWatcher", 
    "absolute_import", 
    "canSelectPrbEntity", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "showHangar", 
    "storage_getter", 
    "vehicleAbilitiesCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel._member_type_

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
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectModeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LastStandBattleScheduler__onEventDisabled", 
    "_LastStandBattleScheduler__onSettingsUpdate", 
    "_doLeave", 
    "_showRandomHangar", 
    "fini", 
    "init", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._showRandomHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_LastStandEntity__difficultyLevelCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "_updateEntityType", 
    "_updateVehiclesWatcher", 
    "currentQueueType", 
    "doSelectAction", 
    "fini", 
    "init", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "queue", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._accountComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.currentQueueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_LastStandEntryPoint__difficultyLevelCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.canSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.pre_queue.entity.getFirstNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.pre_queue.entity.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.pre_queue.entity.vehicleAbilitiesCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- last_stand.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._accountComponent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.queue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._showRandomHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)