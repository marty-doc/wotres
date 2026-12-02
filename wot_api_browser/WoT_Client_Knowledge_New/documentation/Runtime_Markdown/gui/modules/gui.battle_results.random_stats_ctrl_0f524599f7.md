# gui.battle_results.random_stats_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.random_stats_ctrl
- **Objects:** 75
- **Updated:** 2026-12-02 11:04:38

## Objects

### gui.battle_results.random_stats_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/random_stats_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleResults", 
    "IBattleResultStatsCtrl", 
    "IBattleSessionProvider", 
    "PLAYER_TEAM_RESULT", 
    "RandomBattleResultStatsCtrl", 
    "SoftException", 
    "WinStatus", 
    "dependency", 
    "pushNoBattleResultsDataMessage", 
    "showBattleResultsWindow", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleResults(results, reusable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.BattleResults.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.random_stats_ctrl.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RandomBattleResultStatsCtrl__sessionProvider", 
    "_RandomBattleResultStatsCtrl__setBattleContext", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.random_stats_ctrl.WinStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.random_stats_ctrl.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_results.random_stats_ctrl.showBattleResultsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID, bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.RandomBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.random_stats_ctrl.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.isWin (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.isValid (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.isLose (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.WinStatus - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.WinStatus.empty (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.BattleResults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.random_stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.BattleResults._make (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.BattleResults - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.BattleResults.results (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.BattleResults._replace (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.random_stats_ctrl.BattleResults._asdict (Runtime class dictionary)
- gui.battle_results.random_stats_ctrl.BattleResults - **DECLARES_PROPERTY** -> gui.battle_results.random_stats_ctrl.BattleResults.reusable (Runtime property descriptor)
- gui.battle_results.random_stats_ctrl.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)