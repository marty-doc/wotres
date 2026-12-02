# ClientSelectableHangarsSwitcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientSelectableHangarsSwitcher
- **Objects:** 98
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientSelectableHangarsSwitcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientSelectableHangarsSwitcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE_SCENE", 
    "BigWorld", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableHangarsSwitcher", 
    "ClientSelectableObject", 
    "FESTIVAL_SCENE", 
    "IBattleRoyaleController", 
    "IHangarSpace", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.BATTLE_ROYALE_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLE_ROYALE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Vehicle Physics and Movement

### ClientSelectableHangarsSwitcher.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientSelectableHangarsSwitcher__clear", 
    "_ClientSelectableHangarsSwitcher__isHangarVehicleEntity", 
    "_ClientSelectableHangarsSwitcher__onCameraEntityUpdated", 
    "_ClientSelectableHangarsSwitcher__selectRandomBattle", 
    "_ClientSelectableHangarsSwitcher__selectRoyaleBattle", 
    "battleRoyale", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Entities and Components, Hangar and Garage, BigWorld Engine, Equipment and Consumables

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### ClientSelectableHangarsSwitcher.ClientSelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input

### ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.FESTIVAL_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FESTIVAL

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableHangarsSwitcher.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### ClientSelectableHangarsSwitcher.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### ClientSelectableHangarsSwitcher._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

## Relationships

- ClientSelectableHangarsSwitcher - **IMPORTS** -> logging (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ClientSelectableHangarsSwitcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.space (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.init (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.destroy (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.isPremium (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.spaceID (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.spacePath (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.inited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_PROPERTY** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats (Runtime class dictionary)
- ClientSelectableHangarsSwitcher - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher - **DECLARES_METHOD** -> ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle (Runtime class dictionary)