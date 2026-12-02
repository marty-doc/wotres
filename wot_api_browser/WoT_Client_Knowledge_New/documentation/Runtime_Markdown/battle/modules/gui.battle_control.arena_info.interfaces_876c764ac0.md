# gui.battle_control.arena_info.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.interfaces
- **Objects:** 199
- **Updated:** 2026-12-02 11:03:54

## Objects

### gui.battle_control.arena_info.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "IAimingSoundsCtrl", 
    "IAnonymizerFakesController", 
    "IAppearanceCacheController", 
    "IArenaController", 
    "IArenaLoadController", 
    "IArenaPeriodController", 
    "IArenaVehiclesController", 
    "IAutoShootController", 
    "IBRVOIPController", 
    "IBattleController", 
    "IBattleFieldController", 
    "IBattleSpamController", 
    "IContactsAndPersonalInvitationsController", 
    "IContactsController", 
    "IMapZonesController", 
    "INitroController", 
    "IOverrideSettingsController", 
    "IPersonalInvitationsController", 
    "IPointsOfInterestController", 
    "IPrebattleSetupController", 
    "IPrebattleSetupsController", 
    "IProgressionController", 
    "IRadarController", 
    "ISpawnController", 
    "ITeamsBasesController", 
    "IVSEHUDSettingsController", 
    "IVehicleCountController", 
    "IVehiclesAndPersonalInvitationsController", 
    "IVehiclesAndPositionsController", 
    "IViewPointsController", 
    "IW2GTBattleController", 
    "ViewComponentsController", 
    "_SCOPE", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "startControl", 
    "stopControl", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.updateDispersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "getCtrlScope", 
    "mute", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "unmute"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.mute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeTmpIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.unmute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAppearance", 
    "reloadAppearance"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getControllerID", 
    "getCtrlScope", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IAutoShootController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isBurstActive", 
    "processShootCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAutoShootController.isBurstActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IAutoShootController.processShootCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.arena_info.interfaces.IAutoShootController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IAutoShootController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isJoined", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBRVOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBRVOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### gui.battle_control.arena_info.interfaces.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.interfaces.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleController"
}

### gui.battle_control.arena_info.interfaces.IBattleFieldController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBattleFieldController.getAliveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IBattleFieldController.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IBattleSpamController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "filterAllyHitMessage", 
    "filterAutoShootTracerSound", 
    "filterFullscreenEffects", 
    "filterMarkersHitState"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAutoShootTracerSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

**Additional Topics:** Sound and Audio, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterFullscreenEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IBattleSpamController.filterMarkersHitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, stateKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IBattleSpamController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IContactsController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IContactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateUserTags", 
    "invalidateUsersTags"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IContactsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.interfaces.IContactsController.invalidateUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IContactsController.invalidateUsersTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IContactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IMapZonesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "onMarkerFromZoneRemoved", 
    "onMarkerProgressUpdated", 
    "onMarkerToZoneAdded", 
    "onTransformedZoneRemoved", 
    "onZoneTransformed", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarkerAccess, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.arena_info.interfaces.IMapZonesController.addTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.enterRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.interfaces.IMapZonesController.enterWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.exitRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.interfaces.IMapZonesController.exitWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.getTransformedZones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.getZoneMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeRandomEventZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeTransformedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.IMapZonesController.removeWeatherZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IMapZonesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.interfaces.INitroController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "processNitroCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.INitroController.processNitroCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.INitroController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.arena_info.interfaces.INitroController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.INitroController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "defaultTab", 
    "disabledTabs", 
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.defaultTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IOverrideSettingsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateInvitationsStatuses"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.invalidateInvitationsStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vos, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getPoiEntity", 
    "getPoiState", 
    "getVehicleCapturingPoiGO", 
    "onPoiCaptured", 
    "onPoiEquipmentUsed", 
    "onPoiInvaderDestroyed"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getVehicleCapturingPoiGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName, entityGameObject, vehicleID, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPointsOfInterestController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getCtrlScope", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehiclesList", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "onBattleStarted", 
    "onSelectionConfirmed", 
    "onTeammateSelectionStatuses", 
    "onVehicleChanged", 
    "onVehiclesListUpdated", 
    "setAvailableVehicles", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.chooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.confirmVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isVehicleStateIndicatorAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.setAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.switchPrebattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateConfirmationStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getCtrlScope", 
    "getPrebattleSetupsVehicle", 
    "getPrebattleVehicleID", 
    "getSlotItem", 
    "isArenaLoaded", 
    "isSelectionStarted", 
    "onCurrentShellUpdate", 
    "setCrew", 
    "setDisabledSwitches", 
    "setDynSlotType", 
    "setEnhancements", 
    "setPlayerVehicle", 
    "setPostProgression", 
    "setRespawnReloadFactor", 
    "setSetups", 
    "setSetupsIndexes", 
    "setSiegeState", 
    "setVehicleAttrs", 
    "stopSelection", 
    "switchLayout"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleSetupsVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, layout, slotId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isArenaLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isSelectionStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.onCurrentShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDisabledSwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, groupIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDynSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, dynSlotTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, enhancements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setRespawnReloadFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, reloadFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, setups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetupsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setVehicleAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.stopSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.switchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IPrebattleSetupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addRuntimeView", 
    "getCurrentVehicle", 
    "getCurrentVehicleLevel", 
    "getInstalledOnVehicleAnalogByIntCD", 
    "getModule", 
    "getWindowCtrl", 
    "isModuleSelected", 
    "isVehicleReady", 
    "maxLevel", 
    "mayInstallModule", 
    "mayInstallModuleOnVehicle", 
    "onVehicleUpgradeFinished", 
    "onVehicleUpgradeStarted", 
    "removeRuntimeView", 
    "setAverageBattleLevel", 
    "updateVehicleReadinessTime", 
    "updateVehicleXP", 
    "updateXP", 
    "vehicleUpgradeRequest", 
    "vehicleUpgradeResponse", 
    "vehicleVisualChangingFinished", 
    "vehicleVisualChangingStarted"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.getInstalledOnVehicleAnalogByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.getModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.getWindowCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.isModuleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.isVehicleReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.maxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModuleOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleItem, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.setAverageBattleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.updateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, observedVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, moduleItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, successfullyProcessed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_control.arena_info.interfaces.IRadarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "activateRadar", 
    "addRuntimeView", 
    "removeRuntimeView", 
    "updateRadarReadiness", 
    "updateRadarReadinessTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IRadarController.activateRadar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IRadarController.addRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IRadarController.removeRuntimeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarReadinessTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IRadarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.ISpawnController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showSpawnPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.ISpawnController.showSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ISpawnController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.ITeamsBasesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "removeTeamsBases"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.interfaces.ITeamsBasesController.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ITeamsBasesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getItemSettings", 
    "getSettings", 
    "onItemSettingsChanged", 
    "onSettingsChanged", 
    "setItemSettings", 
    "setSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setItemSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, itemID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsID, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.interfaces.IVehicleCountController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "updateAttachedVehicle", 
    "updateLives"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehicleCountController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehicleCountController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehicleCountController.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehicleCountController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtrlScope"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.arena_info.interfaces.IPersonalInvitationsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCtrlScope", 
    "updatePositions"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.interfaces.IViewPointsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "updateAttachedVehicle", 
    "updateViewPoints"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IViewPointsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IViewPointsController.updateAttachedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.arena_info.interfaces.IViewPointsController.updateViewPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IViewPointsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.arena_info.interfaces.IW2GTBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtrlScope", 
    "isActive", 
    "isArenaSuitable", 
    "onStageChanged"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.IW2GTBattleController.isArenaSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.IW2GTBattleController"
}

### gui.battle_control.arena_info.interfaces.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.arena_info.interfaces.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.arena_info.interfaces.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.interfaces.ViewComponentsController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.arena_info.interfaces._SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.arena_info.interfaces.IMapZonesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IMapZonesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IMapZonesController.addTransformedZone (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleFieldController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IContactsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IContactsController.invalidateUsersTags (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IContactsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IContactsController.invalidateUserTags (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ITeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IW2GTBattleController.isArenaSuitable (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IW2GTBattleController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IW2GTBattleController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IW2GTBattleController.isActive (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAutoShootController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleSpamController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleSpamController.filterFullscreenEffects (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAllyHitMessage (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleSpamController.filterAutoShootTracerSound (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleSpamController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleSpamController.filterMarkersHitState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.getInstalledOnVehicleAnalogByIntCD (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.addRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeRequest (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicleLevel (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.isModuleSelected (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.getModule (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.removeRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.getCurrentVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.isVehicleReady (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.vehicleVisualChangingFinished (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.vehicleUpgradeResponse (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleReadinessTime (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModuleOnVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.updateXP (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.mayInstallModule (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.getWindowCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.setAverageBattleLevel (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IProgressionController.maxLevel (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IProgressionController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IProgressionController.updateVehicleXP (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getItemSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.setItemSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVSEHUDSettingsController.getSettings (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAnonymizerFakesController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehicleCountController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehicleCountController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehicleCountController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVehicleCountController.updateLives (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehicleCountController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVehicleCountController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController.defaultTab (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IOverrideSettingsController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController.disabledTabs (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IRadarController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IRadarController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IRadarController.activateRadar (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IRadarController.addRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IRadarController.removeRuntimeView (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadiness (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IRadarController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IRadarController.updateRadarReadinessTime (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController.updatePositions (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getVehicleCapturingPoiGO (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPointsOfInterestController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPointsOfInterestController.getPoiEntity (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces._SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IContactsAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPersonalInvitationsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPersonalInvitationsController.invalidateInvitationsStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IArenaController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaController.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IArenaController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IArenaController.getControllerID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.INitroController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.INitroController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.INitroController.processNitroCmd (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.INitroController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.INitroController.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getVehiclesList (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.chooseVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipSupported (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IBRVOIPController.toggleChannelConnection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IBRVOIPController.isJoined (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IBRVOIPController.isVoipEnabled (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces.IBRVOIPController - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.interfaces.IBRVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- gui.battle_control.arena_info.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.arena_info.interfaces.ISpawnController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.ISpawnController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.ISpawnController.showSpawnPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.startControl (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl.updateDispersion (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDisabledSwitches (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setEnhancements (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.switchLayout (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isArenaLoaded (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setCrew (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setDynSlotType (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetups (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleSetupsVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getPrebattleVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getSlotItem (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.isSelectionStarted (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setRespawnReloadFactor (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setPostProgression (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.stopSelection (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSetupsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.setSiegeState (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IPrebattleSetupsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupsController.onCurrentShellUpdate (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IViewPointsController.updateViewPoints (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IViewPointsController.updateAttachedVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IViewPointsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IViewPointsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPersonalInvitationsController (Runtime class __bases__)
- gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController - **DECLARES_METHOD** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController.getCtrlScope (Runtime class dictionary)