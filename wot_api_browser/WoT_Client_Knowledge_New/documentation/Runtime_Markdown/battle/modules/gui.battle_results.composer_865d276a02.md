# gui.battle_results.composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.composer
- **Objects:** 70
- **Updated:** 2026-12-02 11:04:31

## Objects

### gui.battle_results.composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "CyberSportStatsComposer", 
    "EpicStatsComposer", 
    "IBattleResultStatsCtrl", 
    "IMapsTrainingController", 
    "MapsTrainingStatsComposer", 
    "RandomBattleResultStatsCtrl", 
    "RankedBattlesStatsComposer", 
    "RegularStatsComposer", 
    "StatsComposer", 
    "StrongholdBattleStatsComposer", 
    "StrongholdSortieBattleStatsComposer", 
    "base", 
    "dependency", 
    "event_dispatcher", 
    "registerBattleResultStatsCtrl", 
    "showLegacyBattleResultsWindow", 
    "templates", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.CyberSportStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.EpicStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_registerTabs"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.EpicStatsComposer._registerTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.EpicStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.composer.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.composer.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fromNotifications", 
    "clear", 
    "getVO", 
    "mapsTrainingController", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.MapsTrainingStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.MapsTrainingStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.composer.RandomBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RandomBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RandomBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RankedBattlesStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getResultsTeamsVO", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.RankedBattlesStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.RankedBattlesStatsComposer.getResultsTeamsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.RankedBattlesStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.composer.RegularStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.RegularStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.RegularStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer._getBattlePassBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer._registerTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.composer.StatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.StrongholdBattleStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.composer.StrongholdSortieBattleStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_results.composer.registerBattleResultStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.composer.showLegacyBattleResultsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_results.composer - **IMPORTS** -> gui.battle_results.templates (Runtime module namespace reference)
- gui.battle_results.composer.RankedBattlesStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.RankedBattlesStatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.RankedBattlesStatsComposer.getResultsTeamsVO (Runtime class dictionary)
- gui.battle_results.composer.EpicStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.EpicStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.EpicStatsComposer._registerTabs (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.composer.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.composer.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.reset (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.battle_results.composer.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.battle_results.composer.IMapsTrainingController - **DECLARES_METHOD** -> gui.battle_results.composer.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl._RandomBattleResultStatsCtrl__setBattleContext (Runtime class dictionary)
- gui.battle_results.composer.RandomBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.RandomBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.composer.RegularStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.RegularStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.MapsTrainingStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.MapsTrainingStatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.MapsTrainingStatsComposer.getVO (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.MapsTrainingStatsComposer.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.MapsTrainingStatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.MapsTrainingStatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.MapsTrainingStatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.battle_results.composer.StatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer.setResults (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer.getVO (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer._getBattlePassBlock (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer._registerTabs (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer.clear (Runtime class dictionary)
- gui.battle_results.composer.StatsComposer - **DECLARES_METHOD** -> gui.battle_results.composer.StatsComposer.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.composer.StrongholdSortieBattleStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.composer.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- gui.battle_results.composer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.composer.CyberSportStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- gui.battle_results.composer.StrongholdBattleStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)