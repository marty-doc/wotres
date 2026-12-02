# gui.battle_control.battle_session

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.battle_session
- **Objects:** 224
- **Updated:** 2026-12-02 11:03:56

## Objects

### gui.battle_control.battle_session

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/battle_session.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ArenaDataProvider", 
    "AvatarRequestsController", 
    "BattleClientCache", 
    "BattleContext", 
    "BattleExitResult", 
    "BattleReplay", 
    "BattleSessionProvider", 
    "BigWorld", 
    "Event", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "ListenersCollection", 
    "SeasonType", 
    "VEHICLE_VIEW_STATE", 
    "VIEW_COMPONENT_RULE", 
    "absolute_import", 
    "adisp_async", 
    "arena_visitor", 
    "avatar_getter", 
    "controllers", 
    "createComponentsBridge", 
    "g_playerEvents", 
    "g_tankActiveCamouflage", 
    "invitations", 
    "namedtuple", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE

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

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "_ArenaDataProvider__accountVIDs", 
    "_ArenaDataProvider__addVehicleInfoVO", 
    "_ArenaDataProvider__avatarsVIDs", 
    "_ArenaDataProvider__checkRequiredData", 
    "_ArenaDataProvider__description", 
    "_ArenaDataProvider__findSquads", 
    "_ArenaDataProvider__getStateFlag", 
    "_ArenaDataProvider__invitationStatuses", 
    "_ArenaDataProvider__playerTeam", 
    "_ArenaDataProvider__playerVehicleID", 
    "_ArenaDataProvider__setPersonalDataOnce", 
    "_ArenaDataProvider__squadFinder", 
    "_ArenaDataProvider__teamsOnArena", 
    "_ArenaDataProvider__tryToGetRequiredData", 
    "_ArenaDataProvider__vInfoVOs", 
    "_ArenaDataProvider__vStatsVOs", 
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getAttachedVehicleID", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfSquads", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isGeneral", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "isVehiclePresented", 
    "lobbyContext", 
    "switchCurrentTeam", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleDogTag", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleSpottedStatus", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IArenaDataProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__checkRequiredData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__findSquads

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__getStateFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, flagName, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.buildStatsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.buildVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.clearInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.clearStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.defaultInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getActiveVehiclesGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getAlliesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getAllyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getAllyVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getAttachedVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getEnemiesVehiclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getEnemyTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getNumberOfTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getPersonalDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getTeamIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getTeamsOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getVehIDByAccDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesCountInPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesInfoIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesItemsGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getVehiclesStatsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isAllyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isEnemyTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isGeneral

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isMultipleTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ArenaDataProvider.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ArenaDataProvider.isRequiredDataExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.isVehiclePresented

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.switchCurrentTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.updateChatCommandState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, chatCommandState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_session.ArenaDataProvider.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isStatic, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleSpottedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, spottedStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ArenaDataProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.AvatarRequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.AvatarRequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.AvatarRequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.AvatarRequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.AvatarRequestsController.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_packRecord", 
    "_unpackRecord", 
    "_unpackRecordHeader", 
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleClientCache"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache._packRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache._unpackRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, record, chunk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache._unpackRecordHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offset, buf)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleClientCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleClientCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.BattleContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_isInTeams", 
    "areQuestsEnabledForArena", 
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isGeneral", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleContext"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext._isInTeams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.areQuestsEnabledForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.createPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.extractLastArenaWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaRespawnIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getArenaWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Localization and Text

### gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Localization and Text

### gui.battle_control.battle_session.BattleContext.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getGuiEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.battle_control.battle_session.BattleContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getPlayerFullNameParts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getPlayerGuiProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getPlayerName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getSelectedQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.battle_control.battle_session.BattleContext.getSelectedQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.battle_control.battle_session.BattleContext.getSessionIDByVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getTeamName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getVehIDBySessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.hasSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isAlly

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isEnemy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isGeneral

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isInTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.BattleContext.isPlayerObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.BattleContext.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.resetPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.setLastArenaWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.setPlayerFullNameFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleContext.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_control.battle_session.BattleExitResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleExitResult(isDeserter, playerInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDeserter", 
    "playerInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleExitResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleExitResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleExitResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleExitResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleExitResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleExitResult.isDeserter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleExitResult.playerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleExitResult"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_BattleSessionProvider__arenaDP", 
    "_BattleSessionProvider__arenaListeners", 
    "_BattleSessionProvider__arenaVisitor", 
    "_BattleSessionProvider__battleCache", 
    "_BattleSessionProvider__ctx", 
    "_BattleSessionProvider__dynamicRepo", 
    "_BattleSessionProvider__invitations", 
    "_BattleSessionProvider__isReplayPlaying", 
    "_BattleSessionProvider__onMapsTrainingExit", 
    "_BattleSessionProvider__pe_onBattleResultsReceived", 
    "_BattleSessionProvider__requestsCtrl", 
    "_BattleSessionProvider__sharedRepo", 
    "_BattleSessionProvider__viewComponentsBridge", 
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
    "skeletons.gui.battle_session.IBattleSessionProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActiveVehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_session.BattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_control.battle_session.BattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.battle_session.BattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

### gui.battle_control.battle_session.BattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_control.battle_session.BattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.battle_session.BattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.BattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.BattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider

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

### gui.battle_control.battle_session.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.battle_control.battle_session.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.battle_control.battle_session.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.battle_control.battle_session.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

### gui.battle_control.battle_session.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.battle_control.battle_session.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.battle_session.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.battle_control.battle_session.ListenersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ListenersCollection__battleCtx", 
    "_ListenersCollection__contacts", 
    "_ListenersCollection__invitations", 
    "_ListenersCollection__loader", 
    "_ListenersCollection__period", 
    "_ListenersCollection__positions", 
    "_ListenersCollection__teamsBases", 
    "_ListenersCollection__vehicles", 
    "_ListenersCollection__viewPoints", 
    "addController", 
    "clear", 
    "removeController", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.listeners._Listener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ListenersCollection.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ListenersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ListenersCollection.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ListenersCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.ListenersCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.ListenersCollection"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_session.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.battle_control.battle_session.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_control.battle_session.VIEW_COMPONENT_RULE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_session.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.battle_session.createComponentsBridge

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.battle_session.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.battle_session.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_control.battle_session.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.battle_control.battle_session.BattleClientCache - **INHERITS** -> skeletons.gui.battle_session.IBattleClientCache (Runtime class __bases__)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache._unpackRecord (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache._unpackRecordHeader (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache._packRecord (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_session.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.battle_session.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.battle_session.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.battle_session.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.battle_session.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.battle_session.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.battle_session.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.battle_session.BattleExitResult - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleExitResult._make (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleExitResult.playerInfo (Runtime property descriptor)
- gui.battle_control.battle_session.BattleExitResult - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleExitResult._replace (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleExitResult._asdict (Runtime class dictionary)
- gui.battle_control.battle_session.BattleExitResult - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleExitResult.isDeserter (Runtime property descriptor)
- gui.battle_control.battle_session - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.battle_session.BattleSessionProvider - **INHERITS** -> skeletons.gui.battle_session.IBattleSessionProvider (Runtime class __bases__)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__pe_onBattleResultsReceived (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.BattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider._BattleSessionProvider__onMapsTrainingExit (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_session.BattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_session - **IMPORTS** -> gui.battle_control.arena_info.invitations (Runtime module namespace reference)
- gui.battle_control.battle_session.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.battle_session.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.battle_session.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.battle_session - **IMPORTS** -> gui.battle_control.arena_visitor (Runtime module namespace reference)
- gui.battle_control.battle_session.ListenersCollection - **INHERITS** -> gui.battle_control.arena_info.listeners._Listener (Runtime class __bases__)
- gui.battle_control.battle_session.ListenersCollection - **DECLARES_METHOD** -> gui.battle_control.battle_session.ListenersCollection.removeController (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection - **DECLARES_METHOD** -> gui.battle_control.battle_session.ListenersCollection.clear (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection - **DECLARES_METHOD** -> gui.battle_control.battle_session.ListenersCollection.stop (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection - **DECLARES_METHOD** -> gui.battle_control.battle_session.ListenersCollection.start (Runtime class dictionary)
- gui.battle_control.battle_session.ListenersCollection - **DECLARES_METHOD** -> gui.battle_control.battle_session.ListenersCollection.addController (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.battle_session.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.battle_session.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.SeasonType - **DECLARES_METHOD** -> gui.battle_control.battle_session.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.battle_control.battle_session - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.battle_session.VIEW_COMPONENT_RULE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.battle_session - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.battle_control.battle_session - **IMPORTS** -> gui.battle_control.controllers (Runtime module namespace reference)
- gui.battle_control.battle_session.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_session.ArenaDataProvider - **INHERITS** -> skeletons.gui.battle_session.IArenaDataProvider (Runtime class __bases__)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__findSquads (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__getStateFlag (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getAttachedVehicleID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.switchCurrentTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isVehiclePresented (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isGeneral (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateVehicleSpottedStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__checkRequiredData (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce (Runtime class dictionary)
- gui.battle_control.battle_session.ArenaDataProvider - **DECLARES_METHOD** -> gui.battle_control.battle_session.ArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.battle_session - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.battle_session.BattleContext - **INHERITS** -> skeletons.gui.battle_session.IBattleContext (Runtime class __bases__)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getTeamName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaWinString (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isInTeam (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isObserver (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaDP (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isSquadMan (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaScreenIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.hasSquadRestrictions (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaTypeName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.start (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isAlly (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext._isInTeams (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.setLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getPlayerName (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.areQuestsEnabledForArena (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isGeneral (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.stop (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaRespawnIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaSmallIcon (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isTeamKiller (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaDescriptionString (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.isEnemy (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getArenaFrameLabel (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getPlayerFullNameParts (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getGuiEventType (Runtime class dictionary)
- gui.battle_control.battle_session.BattleContext - **DECLARES_METHOD** -> gui.battle_control.battle_session.BattleContext.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.battle_session - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.battle_session - **IMPORTS** -> Event (Runtime module namespace reference)