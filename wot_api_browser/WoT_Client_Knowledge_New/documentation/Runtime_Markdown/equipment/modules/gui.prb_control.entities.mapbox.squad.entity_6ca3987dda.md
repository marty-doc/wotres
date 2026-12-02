# gui.prb_control.entities.mapbox.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.squad.entity
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:27

## Objects

### gui.prb_control.entities.mapbox.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BalancedSquadDynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "IMapboxController", 
    "MapboxScheduler", 
    "MapboxSquadActionsHandler", 
    "MapboxSquadActionsValidator", 
    "MapboxSquadEntity", 
    "MapboxSquadEntryPoint", 
    "MapboxVehiclesWatcher", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "SquadSettingsCtx", 
    "Vehicle", 
    "account_helpers", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController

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

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.IMapboxController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MapboxSquadEntity__eventsCache", 
    "_MapboxSquadEntity__lobbyContext", 
    "_MapboxSquadEntity__mapboxCtrl", 
    "_MapboxSquadEntity__onVehicleClientStateChanged", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_showUnitActionNames", 
    "_vehicleStateCondition", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "leave", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Timers and Scheduling

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MapboxVehiclesWatcher__itemsCache", 
    "_MapboxVehiclesWatcher__lobbyContext", 
    "_MapboxVehiclesWatcher__mapboxCtrl", 
    "_MapboxVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### gui.prb_control.entities.mapbox.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Python API and Object Model

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Localization and Text

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Ballistics and Shells, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Clans and Team Play, Entities and Components

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Animation, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Progression and Economy

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, File System and Packages, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Ballistics and Shells, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Turrets and Guns

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.mapbox.squad.entity.Vehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.prb_control.entities.mapbox.squad.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

## Relationships

- gui.prb_control.entities.mapbox.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.isActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.showSurvey (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IMapboxController - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IMapboxController.surveyManager (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._MapboxVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.Vehicle - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler._MapboxScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.mapbox.squad.entity.MapboxSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.mapbox.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)