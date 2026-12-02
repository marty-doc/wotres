# comp7.gui.training_room_external_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/comp7.gui.training_room_external_handlers
- **Objects:** 124
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.gui.training_room_external_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/training_room_external_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_TYPES", 
    "Comp7TrainingLimits", 
    "Comp7TrainingRoomHandler", 
    "Comp7VehiclesWatcher", 
    "IComp7Controller", 
    "IItemsCache", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_STATE", 
    "SYSTEM_MESSAGES", 
    "TrainingRoomBaseHandler", 
    "_canBeComp7Observer", 
    "_getComp7MaxPlayersInTeam", 
    "_isComp7ArenaFilter", 
    "_shouldComp7PlayerStateBeValidated", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "isDemonstrator", 
    "isDemonstratorExpert", 
    "prb_getters"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GUI_TYPE_NAME", 
    "getAdditionalInfo", 
    "getArenaData", 
    "getArenaFilter", 
    "getClientMessageData", 
    "getIcon", 
    "getMaxPlayersInTeam", 
    "getObserverValidator", 
    "getPrebattleLimits", 
    "getPrebattlePropertyChecker", 
    "getVehicleWatcherType", 
    "isEnabledForGuiTypeName", 
    "playerReadyHandler"
  ], 
  "bases": [
    "gui.training_room_external_handlers.TrainingRoomBaseHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getArenaFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getClientMessageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getObserverValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getPrebattleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getPrebattlePropertyChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getVehicleWatcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.isEnabledForGuiTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.playerReadyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7VehiclesWatcher__comp7Ctrl", 
    "_Comp7VehiclesWatcher__itemsCache", 
    "_Comp7VehiclesWatcher__lobbyContext", 
    "_Comp7VehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.training_room_external_handlers.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.training_room_external_handlers.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.training_room_external_handlers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.PREBATTLE_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.PREBATTLE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IDLE", 
    "IN_BATTLE", 
    "IN_QUEUE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getAdditionalInfo", 
    "getArenaData", 
    "getArenaFilter", 
    "getClientMessageData", 
    "getIcon", 
    "getMaxPlayersInTeam", 
    "getObserverValidator", 
    "getPrebattleLimits", 
    "getPrebattlePropertyChecker", 
    "getVehicleWatcherType", 
    "isEnabledForGuiTypeName", 
    "playerReadyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers._canBeComp7Observer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.training_room_external_handlers._getComp7MaxPlayersInTeam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers._isComp7ArenaFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers._shouldComp7PlayerStateBeValidated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (propertyName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### comp7.gui.training_room_external_handlers.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### comp7.gui.training_room_external_handlers.isDemonstrator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.training_room_external_handlers.isDemonstratorExpert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- comp7.gui.training_room_external_handlers - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.training_room_external_handlers.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.Comp7TrainingLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher.start (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattlePropertyChecker (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getIcon (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getMaxPlayersInTeam (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.playerReadyHandler (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.isEnabledForGuiTypeName (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getClientMessageData (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getObserverValidator (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaFilter (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getPrebattleLimits (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getArenaData (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getVehicleWatcherType (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.TrainingRoomBaseHandler.getAdditionalInfo (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IItemsCache.items (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IItemsCache.update (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IItemsCache.init (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IItemsCache - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.all (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- comp7.gui.training_room_external_handlers - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.training_room_external_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.training_room_external_handlers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.training_room_external_handlers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **INHERITS** -> gui.training_room_external_handlers.TrainingRoomBaseHandler (Runtime class __bases__)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getPrebattlePropertyChecker (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getIcon (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getMaxPlayersInTeam (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.playerReadyHandler (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.isEnabledForGuiTypeName (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getClientMessageData (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getObserverValidator (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getArenaFilter (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getPrebattleLimits (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getArenaData (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getVehicleWatcherType (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler - **DECLARES_METHOD** -> comp7.gui.training_room_external_handlers.Comp7TrainingRoomHandler.getAdditionalInfo (Runtime class dictionary)
- comp7.gui.training_room_external_handlers.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)