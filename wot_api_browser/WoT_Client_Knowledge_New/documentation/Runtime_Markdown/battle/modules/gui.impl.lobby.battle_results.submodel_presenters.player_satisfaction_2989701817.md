# gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction
- **Objects:** 58
- **Updated:** 2026-12-02 11:10:57

## Objects

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/submodel_presenters/player_satisfaction.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "BattleResultsSubPresenter", 
    "IBattleResultsService", 
    "PlayerSatisfactionModel", 
    "PlayerSatisfactionStates", 
    "PlayerSatisfactionSubPresenter", 
    "RatingEnum", 
    "TYPE_CHECKING", 
    "_CHOICE_TO_RATING_MAP", 
    "_RATING_TO_CHOICE_MAP", 
    "_logger", 
    "args2params", 
    "dependency", 
    "logging", 
    "playerSatisfactionSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getIsPlayerSatisfactionInterfaceEnabled", 
    "getState", 
    "onSatisfactionRatingSelected", 
    "setIsPlayerSatisfactionInterfaceEnabled", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getIsPlayerSatisfactionInterfaceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setIsPlayerSatisfactionInterfaceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionSubPresenter__battleResults", 
    "_getEvents", 
    "arenaUniqueId", 
    "getViewModelType", 
    "packBattleResults", 
    "selectedChoice", 
    "viewModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.arenaUniqueId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.selectedChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getIsPlayerSatisfactionInterfaceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setIsPlayerSatisfactionInterfaceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.arenaUniqueId (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)