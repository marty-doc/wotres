# comp7.gui.battle_control.controllers.repositories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.battle_control.controllers.repositories
- **Objects:** 139
- **Updated:** 2026-12-02 10:58:03

## Objects

### comp7.gui.battle_control.controllers.repositories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/battle_control/controllers/repositories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "Comp7AppearanceCacheController", 
    "Comp7BattleSoundController", 
    "Comp7ControllerRepository", 
    "Comp7VOIPController", 
    "Comp7VehicleBanController", 
    "IComp7Controller", 
    "PrebattleSetupController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "reloadAppearance", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7ControllerRepository__comp7Controller", 
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_Comp7VOIPController__VOIPManager", 
    "_Comp7VOIPController__arenaBonusType", 
    "_Comp7VOIPController__clearCooldown", 
    "_Comp7VOIPController__cooldownCallback", 
    "_Comp7VOIPController__getMessage", 
    "_Comp7VOIPController__handleKeyEvent", 
    "_Comp7VOIPController__isSoloPlayer", 
    "_Comp7VOIPController__isTeamChannelAvailable", 
    "_Comp7VOIPController__messageShown", 
    "_Comp7VOIPController__onChannelAvailable", 
    "_Comp7VOIPController__restoreChannelState", 
    "_Comp7VOIPController__sessionProvider", 
    "_Comp7VOIPController__subscribe", 
    "_Comp7VOIPController__tryActivateVOIP", 
    "_Comp7VOIPController__tryShowInfoMessage", 
    "_Comp7VOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_Comp7VehicleBanController__updatePhase", 
    "bannedVehicles", 
    "candidatesForBan", 
    "chooseVehicleForBan", 
    "confirmBanVehicle", 
    "getArenaPrebattlePhase", 
    "getControllerID", 
    "getPlayerChoiceForBan", 
    "getVehicleCopies", 
    "isVehicleBanEnabled", 
    "startControl", 
    "stopControl", 
    "updatePlayersChoiceForBan", 
    "updateVehicleCopiesInfo", 
    "vehicleBanEndTime", 
    "vehiclePrepickEndTime", 
    "vehiclesListForBan"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerDatabaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playersChoiceForBan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCopiesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_PrebattleSetupController__extendWithDataFromList", 
    "_PrebattleSetupController__makeGUIVehicle", 
    "_PrebattleSetupController__sessionProvider", 
    "_PrebattleSetupController__updatePeriod", 
    "_updatePreBattleSetup", 
    "chooseVehicle", 
    "confirmVehicleSelection", 
    "getControllerID", 
    "getCurrentGUIVehicle", 
    "getCurrentVehicleInfo", 
    "getVehicleHealth", 
    "getVehiclesList", 
    "invalidatePeriodInfo", 
    "isSelectionConfirmed", 
    "isVehicleStateIndicatorAllowed", 
    "setAvailableVehicles", 
    "setPeriodInfo", 
    "startControl", 
    "stopControl", 
    "switchPrebattleSetup", 
    "updateConfirmationStatuses", 
    "updateSpawnPoints", 
    "updateVehicleInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IPrebattleSetupController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_control.controllers.repositories.PrebattleSetupController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.ClassicControllersRepository.create (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository._getAppearanceCacheController (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7ControllerRepository.create (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7BattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.reloadAppearance (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7AppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **INHERITS** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__isSoloPlayer (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__arenaBonusType (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__onChannelAvailable (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.arenaLoadCompleted (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__VOIPManager (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__getMessage (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__subscribe (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__unsubscribe (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isJoined (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__handleKeyEvent (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__clearCooldown (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__restoreChannelState (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VOIPController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IPrebattleSetupController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isVehicleStateIndicatorAllowed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__extendWithDataFromList (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._updatePreBattleSetup (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__updatePeriod (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentGUIVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateConfirmationStatuses (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController._PrebattleSetupController__makeGUIVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setAvailableVehicles (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getCurrentVehicleInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehiclesList (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.invalidatePeriodInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.isSelectionConfirmed (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateVehicleInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.confirmVehicleSelection (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.setPeriodInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.updateSpawnPoints (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.chooseVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getVehicleHealth (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.PrebattleSetupController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.PrebattleSetupController.switchPrebattleSetup (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.isVehicleBanEnabled (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclesListForBan (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updatePlayersChoiceForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.stopControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getArenaPrebattlePhase (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.chooseVehicleForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getPlayerChoiceForBan (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehicleBanEndTime (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getVehicleCopies (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.bannedVehicles (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.confirmBanVehicle (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.updateVehicleCopiesInfo (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.candidatesForBan (Runtime property descriptor)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.startControl (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_METHOD** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.getControllerID (Runtime class dictionary)
- comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController - **DECLARES_PROPERTY** -> comp7.gui.battle_control.controllers.repositories.Comp7VehicleBanController.vehiclePrepickEndTime (Runtime property descriptor)