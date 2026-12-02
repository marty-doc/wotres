# arena_components.battle_royale_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_components.battle_royale_component
- **Objects:** 88
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_components.battle_royale_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/arena_components/battle_royale_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleRoyaleComponent", 
    "BigWorld", 
    "ClientArenaComponent", 
    "Event", 
    "IBattleRoyaleController", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleComponent__battleRoyaleController", 
    "_BattleRoyaleComponent__sessionProvider", 
    "dailyBonusFactor", 
    "defeatedTeams", 
    "place", 
    "setBattleRoyalePlace", 
    "setDefeatedTeams"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent.dailyBonusFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent.defeatedTeams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent.place

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent.setBattleRoyalePlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.BattleRoyaleComponent.setDefeatedTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defeatedTeams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.battle_royale_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_components.battle_royale_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.battle_royale_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### arena_components.battle_royale_component.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### arena_components.battle_royale_component.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### arena_components.battle_royale_component.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### arena_components.battle_royale_component.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### arena_components.battle_royale_component.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### arena_components.battle_royale_component.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### arena_components.battle_royale_component.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### arena_components.battle_royale_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.battle_royale_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_components.battle_royale_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### arena_components.battle_royale_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### arena_components.battle_royale_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### arena_components.battle_royale_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### arena_components.battle_royale_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.battle_royale_component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### arena_components.battle_royale_component.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- arena_components.battle_royale_component.BattleRoyaleComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.battle_royale_component.BattleRoyaleComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.BattleRoyaleComponent.setDefeatedTeams (Runtime class dictionary)
- arena_components.battle_royale_component.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.BattleRoyaleComponent.dailyBonusFactor (Runtime property descriptor)
- arena_components.battle_royale_component.BattleRoyaleComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.BattleRoyaleComponent.setBattleRoyalePlace (Runtime class dictionary)
- arena_components.battle_royale_component.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.BattleRoyaleComponent.place (Runtime property descriptor)
- arena_components.battle_royale_component.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.BattleRoyaleComponent.defeatedTeams (Runtime property descriptor)
- arena_components.battle_royale_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- arena_components.battle_royale_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_components.battle_royale_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_components.battle_royale_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.battle_royale_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.fightClick (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getQuests (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_PROPERTY** -> arena_components.battle_royale_component.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getModeState (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isActive (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- arena_components.battle_royale_component.IBattleRoyaleController - **DECLARES_METHOD** -> arena_components.battle_royale_component.IBattleRoyaleController.getStats (Runtime class dictionary)
- arena_components.battle_royale_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_components.battle_royale_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)