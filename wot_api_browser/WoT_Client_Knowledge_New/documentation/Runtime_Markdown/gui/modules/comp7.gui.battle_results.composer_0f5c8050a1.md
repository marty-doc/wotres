# comp7.gui.battle_results.composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.battle_results.composer
- **Objects:** 85
- **Updated:** 2026-12-02 10:58:03

## Objects

### comp7.gui.battle_results.composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/battle_results/composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleResults", 
    "Comp7StatsComposer", 
    "IBattleSessionProvider", 
    "PLAYER_TEAM_RESULT", 
    "StatsComposer", 
    "TournamentComp7StatsComposer", 
    "TrainingComp7StatsComposer", 
    "WinStatus", 
    "_setBattleWinStatus", 
    "absolute_import", 
    "comp7_templates", 
    "dependency", 
    "isDeserter", 
    "pushNoBattleResultsDataMessage", 
    "showBattleResultsWindow", 
    "templates", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.ARENA_BONUS_TYPE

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

### comp7.gui.battle_results.composer.BattleResults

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

### comp7.gui.battle_results.composer.BattleResults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.BattleResults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.BattleResults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.BattleResults.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.BattleResults.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.BattleResults"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer._getBattlePassBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.Comp7StatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.Comp7StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider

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

### comp7.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### comp7.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### comp7.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### comp7.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

### comp7.gui.battle_results.composer.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### comp7.gui.battle_results.composer.PLAYER_TEAM_RESULT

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

### comp7.gui.battle_results.composer.StatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_block", 
    "_getBattlePassBlock", 
    "_registerTabs", 
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer._getBattlePassBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer._registerTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.StatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TournamentComp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer._getBattlePassBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TournamentComp7StatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TournamentComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TrainingComp7StatsComposer__sessionProvider", 
    "_getBattlePassBlock", 
    "getResults", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer._getBattlePassBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.TrainingComp7StatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.TrainingComp7StatsComposer"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus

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

### comp7.gui.battle_results.composer.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.battle_results.composer.WinStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer._setBattleWinStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.isDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7.gui.battle_results.composer.showBattleResultsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID, bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- comp7.gui.battle_results.composer - **IMPORTS** -> gui.battle_results.templates (Runtime module namespace reference)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TrainingComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TrainingComp7StatsComposer.representativeArenaBonusType (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.TournamentComp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.TournamentComp7StatsComposer.representativeArenaBonusType (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.start (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7.gui.battle_results.composer.IBattleSessionProvider - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7.gui.battle_results.composer.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.Comp7StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.Comp7StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.Comp7StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.Comp7StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer.Comp7StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.Comp7StatsComposer.getResults (Runtime class dictionary)
- comp7.gui.battle_results.composer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.battle_results.composer.StatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer.setResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer.getVO (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer.onShowResults (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer._getBattlePassBlock (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer._registerTabs (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer.clear (Runtime class dictionary)
- comp7.gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.StatsComposer.onResultsPosted (Runtime class dictionary)
- comp7.gui.battle_results.composer - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.battle_results.composer.BattleResults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.battle_results.composer.BattleResults - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.BattleResults._make (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.BattleResults.results (Runtime property descriptor)
- comp7.gui.battle_results.composer.BattleResults - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.BattleResults._replace (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.BattleResults._asdict (Runtime class dictionary)
- comp7.gui.battle_results.composer.BattleResults - **DECLARES_PROPERTY** -> comp7.gui.battle_results.composer.BattleResults.reusable (Runtime property descriptor)
- comp7.gui.battle_results.composer.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.isWin (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.isDraw (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.isValid (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.getStatus (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.fromWinnerTeam (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.isLose (Runtime class dictionary)
- comp7.gui.battle_results.composer.WinStatus - **DECLARES_METHOD** -> comp7.gui.battle_results.composer.WinStatus.empty (Runtime class dictionary)
- comp7.gui.battle_results.composer - **IMPORTS** -> comp7.gui.battle_results.templates.comp7_templates (Runtime module namespace reference)