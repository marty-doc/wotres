# gui.ingame_help.detailed_help_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.ingame_help.detailed_help_pages
- **Objects:** 121
- **Updated:** 2026-12-02 11:14:20

## Objects

### gui.ingame_help.detailed_help_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ingame_help/detailed_help_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ACTION_TYPE_TO_LABEL", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BattleRoyalePagesBuilder", 
    "BurnOutPagesBuilder", 
    "CommandMapping", 
    "DetailedHelpPagesBuilder", 
    "DevMapsPagesBuilder", 
    "DualGunPagesBuilder", 
    "HelpHintContext", 
    "HelpPagePriority", 
    "IBattleRoyaleController", 
    "MapboxPagesBuilder", 
    "MechanicsPagesBuilder", 
    "NATIONS_NAMES", 
    "PillboxSiegePagesBuilder", 
    "R", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "RoleTypePagesBuilder", 
    "SiegeModePagesBuilder", 
    "SoftException", 
    "TrackWithinTrackPagesBuilder", 
    "TurboshaftEnginePagesBuilder", 
    "VehicleMechanicKeys", 
    "WheeledPagesBuilder", 
    "_logger", 
    "absolute_import", 
    "addPage", 
    "backport", 
    "buildPagesData", 
    "buildTitle", 
    "chain", 
    "collectIngameHelpPagesBuilders", 
    "dependency", 
    "findFirst", 
    "getReadableKey", 
    "getRolesActions", 
    "getVehicleMechanicsComponents", 
    "getVirtualKey", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeHtmlString", 
    "registerIngameHelpPagesBuilders", 
    "replaceHyphenToUnderscore", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyalePagesBuilder__battleRoyaleController", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder"
}

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder"
}

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder"
}

**Additional Topics:** Battle Logic, User Interface

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_buildKey", 
    "_collectHelpCtx", 
    "buildPages", 
    "collectHelpCtx", 
    "isExclusive", 
    "isSuitableForCtx", 
    "priority"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_STR_PATH", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._STR_PATH

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder"
}

**Additional Topics:** XML and Game Configuration, File System and Packages, User Interface, Resources and Configuration

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.DualGunPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.HelpHintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.ingame_help.detailed_help_pages.HelpPagePriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BURNOUT", 
    "DEFAULT", 
    "DUAL_GUN", 
    "MAPS", 
    "MECHANICS", 
    "PILLBOX_SIEGE", 
    "ROLE_TYPE", 
    "SIEGE_MODE", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_STR_PATH", 
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._STR_PATH

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder"
}

**Additional Topics:** XML and Game Configuration, File System and Packages, User Interface, Resources and Configuration

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MapboxPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_VEHICLE_MECHANIC_KEYS", 
    "_VEHICLE_MECHANIC_PRIORITIES", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.ingame_help.detailed_help_pages.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.ingame_help.detailed_help_pages.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.WheeledPagesBuilder"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.ingame_help.detailed_help_pages.addPage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.buildPagesData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.buildTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.chain"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ingame_help.detailed_help_pages.chain"
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.collectIngameHelpPagesBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.getRolesActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.getVehicleMechanicsComponents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.ingame_help.detailed_help_pages.getVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.ingame_help.detailed_help_pages.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.registerIngameHelpPagesBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.ingame_help.detailed_help_pages.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.ingame_help.detailed_help_pages.HelpHintContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.PillboxSiegePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.chain - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.chain.from_iterable (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.chain - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.chain.next (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MechanicsPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.WheeledPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.WheeledPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.WheeledPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._STR_PATH (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DevMapsPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BurnOutPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.IBattleRoyaleController - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.SiegeModePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.RoleTypePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DualGunPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DualGunPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DualGunPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TrackWithinTrackPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isSuitableForCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder.isExclusive (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder._buildKey (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.HelpPagePriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.TurboshaftEnginePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.BattleRoyalePagesBuilder._collectHelpCtx (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.priority (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._STR_PATH (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MapboxPagesBuilder.buildPages (Runtime class dictionary)
- gui.ingame_help.detailed_help_pages.MapboxPagesBuilder - **DECLARES_METHOD** -> gui.ingame_help.detailed_help_pages.MapboxPagesBuilder._collectHelpCtx (Runtime class dictionary)