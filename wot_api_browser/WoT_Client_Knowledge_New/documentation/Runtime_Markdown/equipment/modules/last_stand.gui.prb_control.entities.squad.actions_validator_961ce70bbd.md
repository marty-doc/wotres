# last_stand.gui.prb_control.entities.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.squad.actions_validator
- **Objects:** 350
- **Updated:** 2026-12-02 11:21:13

## Objects

### last_stand.gui.prb_control.entities.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AsyncReturn", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "ILSController", 
    "IPlatoonController", 
    "LastStandSquadActionsHandler", 
    "LastStandSquadActionsValidator", 
    "LastStandSquadSettingsCtx", 
    "LastStandStateValidator", 
    "SquadActionsHandler", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_RESTRICTION", 
    "ValidationResult", 
    "Vehicle", 
    "absolute_import", 
    "await_callback", 
    "checkVehicleAbilitiesFull", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "showBattleResult", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.CURRENT_QUEUE_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

currentQueueType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController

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

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_updateSquadCtx", 
    "setUnitChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler"
}

**Additional Topics:** User Interface, Events and Handlers

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._getTeamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** User Interface, Events and Handlers

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._setCreatorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._showInviteSentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.processInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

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

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_DIFFICULTY_LEVELS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_difficultyLevels

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult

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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.checkVehicleAbilitiesFull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.squad.actions_validator.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.g_currentVehicle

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

### last_stand.gui.prb_control.entities.squad.actions_validator.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.prb_control.entities.squad.actions_validator.showBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- last_stand.gui.prb_control.entities.squad.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.processInvites (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.execute (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeInit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeFini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.type (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.name (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.level (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.health (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.role (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)