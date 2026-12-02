# gui.battle_control.arena_info.arena_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.arena_vos
- **Objects:** 215
- **Updated:** 2026-12-02 11:03:54

## Objects

### gui.battle_control.arena_info.arena_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/arena_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "BOT_DISPLAY_CLASS_NAMES", 
    "BOT_DISPLAY_STATUS", 
    "BattleRoyaleKeys", 
    "BotNamingType", 
    "ChatCommandVO", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_RANDOM_KEYS", 
    "Enum", 
    "FLAG_ACTION", 
    "GameModeDataVO", 
    "IEventsCache", 
    "IGR_TYPE", 
    "LOG_ERROR", 
    "LocalizableBotName", 
    "PlayerInfoVO", 
    "PlayerRankedInfoVO", 
    "R", 
    "ROLE_TYPE", 
    "TEAM_PANEL_MODE", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_TAGS", 
    "Vehicle", 
    "VehicleActions", 
    "VehicleArenaInfoVO", 
    "VehicleArenaInteractiveStatsVO", 
    "VehicleArenaStatsDict", 
    "VehicleArenaStatsVO", 
    "VehicleMechanicKeys", 
    "VehicleSpottedStatus", 
    "VehicleTypeInfoVO", 
    "_BOT_CLASS_NAME_BY_STATUS", 
    "_BOT_NAME_PLACE_HOLDER", 
    "_BOT_SUFFIX_BY_STATUS", 
    "_DEFAULT_HAS_RESPAWNS", 
    "_DEFAULT_PHYSICAL_SECTOR", 
    "_DEFAULT_PLAYER_GROUP", 
    "_DEFAULT_PLAYER_RANK", 
    "_DELIVERY_STATUS", 
    "_INVALIDATE_OP", 
    "_PLAYER_STATUS", 
    "_VEHICLE_STATUS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "cmp", 
    "collectDisplayedClassTagGetter", 
    "collectGameModeArenaInfoKeys", 
    "defaultdict", 
    "dependency", 
    "getSelectedByLayout", 
    "getVehicleDescrMechanicParams", 
    "getVehicleDescrMechanics", 
    "i18n", 
    "isBattleRoyaleTank", 
    "isObserver", 
    "isPremium", 
    "isPremiumIGR", 
    "layoutComposer", 
    "lmap", 
    "makeHtmlString", 
    "nations", 
    "operator", 
    "registerGameModeArenaInfoKeys", 
    "settings", 
    "total_ordering", 
    "typing", 
    "vehicle_getter", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ARENA_GUI_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AT_SPG_ELITE", 
    "BOSS", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK_ELITE", 
    "SPG_ELITE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BOSS", 
    "ELITE", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS._member_type_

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
  "owner_class": "gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "RANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BotNamingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.BotNamingType.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.BotNamingType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.ChatCommandVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activeChatCommand", 
    "chatCommandFlags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PLAYER_GROUP", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.FLAG_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "LOST", 
    "PICKED_UP_FROM_BASE", 
    "PICKED_UP_FROM_GROUND", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.GameModeDataVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GameModeDataVO__internalData", 
    "_GameModeDataVO__sortingKeys", 
    "getValue", 
    "getValues", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.GameModeDataVO.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.GameModeDataVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.LocalizableBotName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.LocalizableBotName.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (namingType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.LocalizableBotName"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.LocalizableBotName.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.LocalizableBotName"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_PlayerInfoVO__compare", 
    "_PlayerInfoVO__getPersonaMissionIDs", 
    "accountDBID", 
    "avatarSessionID", 
    "clanAbbrev", 
    "eventsCache", 
    "fakeName", 
    "forbidInBattleInvitations", 
    "getPlayerFakeLabel", 
    "getPlayerLabel", 
    "getRandomPersonalMissions", 
    "igrType", 
    "isBot", 
    "isBotWithCustomName", 
    "isPrebattleCreator", 
    "isTeamKiller", 
    "name", 
    "personaMissionIDs", 
    "personalMissionInfo", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__getPersonaMissionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerFakeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getRandomPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBotWithCustomName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerInfoVO.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.PlayerInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.PlayerRankedInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "rank", 
    "rankStep"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.arena_vos.ROLE_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HIDE", 
    "SHOW", 
    "SHOW_WITH_HP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE._member_type_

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
  "owner_class": "gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.battle_control.arena_info.arena_vos.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleActions__ACTIONS", 
    "getBitMask", 
    "isHunting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleActions.getBitMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleActions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleActions.isHunting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleActions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "_VehicleArenaInfoVO__compare", 
    "_VehicleArenaInfoVO__getInvitationStatus", 
    "_VehicleArenaInfoVO__getPlayerStatus", 
    "_VehicleArenaInfoVO__getVehicleStatus", 
    "_VehicleArenaInfoVO__prefixBadge", 
    "_VehicleArenaInfoVO__suffixBadge", 
    "_applyBotDisplayStatus", 
    "_applyBotName", 
    "badges", 
    "botDisplayStatus", 
    "classTagGetter", 
    "dogTag", 
    "dogTagModel", 
    "events", 
    "gameModeSpecific", 
    "getBadgeExtraInfo", 
    "getDisplayedClassTag", 
    "getDisplayedName", 
    "getIGRLabel", 
    "getImprovedRammingAnimationDamage", 
    "getPlayerStatusInTeam", 
    "getSquadID", 
    "getTypeInfo", 
    "hasDualAccuracy", 
    "invitationDeliveryStatus", 
    "isActionsDisabled", 
    "isAlive", 
    "isAutoShootGunVehicle", 
    "isChatCommandsDisabled", 
    "isDualGunVehicle", 
    "isEnemy", 
    "isObserver", 
    "isPlayer", 
    "isPlayerVehicle", 
    "isReady", 
    "isSPG", 
    "isSquadCreator", 
    "isSquadMan", 
    "isTeamKiller", 
    "isTwinGunVehicle", 
    "overriddenBadge", 
    "player", 
    "playerStatus", 
    "prebattleID", 
    "prestigeGradeMarkID", 
    "prestigeLevel", 
    "ranked", 
    "selectedBadge", 
    "selectedSuffixBadge", 
    "squadIndex", 
    "team", 
    "teamPanelMode", 
    "update", 
    "updateEvents", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updatePrestige", 
    "updateRanked", 
    "updateVehicleDogTag", 
    "updateVehicleStatus", 
    "vehicleID", 
    "vehicleStatus", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (forbidInBattleInvitations=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isAlive=, isAvatarReady=, stopRespawn=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotDisplayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getBadgeExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getIGRLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getImprovedRammingAnimationDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Animation, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getPlayerStatusInTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getSquadID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getTypeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.hasDualAccuracy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isActionsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAutoShootGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isChatCommandsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isDualGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadMan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTwinGunVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedSuffixBadge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateInvitationStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePrestige

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateRanked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "capturePts", 
    "clear", 
    "damageDealt", 
    "deathCount", 
    "equipmentDamage", 
    "equipmentKills", 
    "flagActions", 
    "getCapturedFlags", 
    "getTotalDamage", 
    "resourceAbsorbed", 
    "stopRespawn", 
    "team", 
    "teamWinPoints", 
    "update", 
    "winPoints", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getCapturedFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getTotalDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clearInteractiveStats"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict.clearInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_VehicleArenaStatsVO__chatCommand", 
    "_VehicleArenaStatsVO__frags", 
    "_VehicleArenaStatsVO__gameModeSpecific", 
    "_VehicleArenaStatsVO__interactive", 
    "_VehicleArenaStatsVO__spottedStatus", 
    "_VehicleArenaStatsVO__tkills", 
    "chatCommandState", 
    "clearGameModeSpecificStats", 
    "clearInteractiveStats", 
    "enemyKills", 
    "frags", 
    "gameModeSpecific", 
    "interactive", 
    "spottedStatus", 
    "stopRespawn", 
    "tkills", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInteractiveStats", 
    "updateSpottedStatus", 
    "updateVehicleStats", 
    "vehicleID", 
    "winPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.chatCommandState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.enemyKills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.frags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.gameModeSpecific

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.interactive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.spottedStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.stopRespawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.tkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateChatCommandState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommandState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateSpottedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spottedStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateVehicleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.winPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleSpottedStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_VehicleTypeInfoVO__compare", 
    "_VehicleTypeInfoVO__setVehicleData", 
    "chassisType", 
    "classTag", 
    "compactDescr", 
    "getClassName", 
    "getOrderByClass", 
    "guiName", 
    "hasDualAccuracy", 
    "iconName", 
    "iconPath", 
    "improvedRammingAnimationDamage", 
    "isAutoShootGunVehicle", 
    "isDualGunVehicle", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isPremiumIGR", 
    "isTwinGunVehicle", 
    "level", 
    "maxHealth", 
    "name", 
    "nationID", 
    "role", 
    "shortName", 
    "shortNameWithPrefix", 
    "strCompactDescr", 
    "tags", 
    "turretYawLimits", 
    "update", 
    "vehicleMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__setVehicleData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getClassName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getOrderByClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos._BOT_NAME_PLACE_HOLDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0} ({1})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._DEFAULT_HAS_RESPAWNS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._DEFAULT_PHYSICAL_SECTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._DEFAULT_PLAYER_RANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._DELIVERY_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._INVALIDATE_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.arena_info.arena_vos._PLAYER_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ACTION_DISABLED", 
    "IS_PLAYER_SELECTED", 
    "IS_SQUAD_MAN", 
    "IS_SQUAD_PERSONAL", 
    "IS_TEAM_KILLER", 
    "IS_VOIP_DISABLED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos._VEHICLE_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ALIVE", 
    "IS_READY", 
    "NOT_AVAILABLE", 
    "STOP_RESPAWN"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.collectDisplayedClassTagGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.collectGameModeArenaInfoKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_vos.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.getSelectedByLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badgesIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.getVehicleDescrMechanics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.isBattleRoyaleTank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_vos.isObserver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_vos.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.arena_info.arena_vos.isPremiumIGR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_control.arena_info.arena_vos.layoutComposer

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Maps and Environment

### gui.battle_control.arena_info.arena_vos.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.registerGameModeArenaInfoKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, gameModeSpecificKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_vos.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getOrderByClass (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO.getClassName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleTypeInfoVO._VehicleTypeInfoVO__setVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsDict.clearInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_CLASS_NAMES._member_type_ (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleActions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleActions - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleActions.isHunting (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleActions - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleActions.getBitMask (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BotNamingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BotNamingType - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BotNamingType.parse (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.GameModeDataVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValues (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.GameModeDataVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.GameModeDataVO.getValue (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys._member_type_ (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BattleRoyaleKeys.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isReady (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedClassTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getIGRLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getBadgeExtraInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedBadge (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.selectedSuffixBadge (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isChatCommandsDisabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getTypeInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isDualGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.hasDualAccuracy (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getPlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAlive (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isActionsDisabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getSquadID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updatePrestige (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotDisplayStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSquadCreator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._VehicleArenaInfoVO__getVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isSPG (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isTwinGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isEnemy (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO._applyBotName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getDisplayedName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.getPlayerStatusInTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.updateRanked (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInfoVO.isAutoShootGunVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos._INVALIDATE_OP - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos._VEHICLE_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.ChatCommandVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.fini (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.start (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.stop (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.init (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBotWithCustomName (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__compare (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.isBot (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerFakeLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getRandomPersonalMissions (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO.getPlayerLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerInfoVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.PlayerInfoVO._PlayerInfoVO__getPersonaMissionIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.LocalizableBotName.parse (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.LocalizableBotName - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.LocalizableBotName.create (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.PlayerRankedInfoVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos._DELIVERY_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.defaultdict - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getCapturedFlags (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.getTotalDamage (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaInteractiveStatsVO.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.interactive (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.chatCommandState (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateSpottedStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.winPoints (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.stopRespawn (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.tkills (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.gameModeSpecific (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.spottedStatus (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.enemyKills (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.frags (Runtime property descriptor)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.VehicleArenaStatsVO.clearInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.TEAM_PANEL_MODE._member_type_ (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF (Instance found in module global namespace)
- gui.battle_control.arena_info.arena_vos.VehicleSpottedStatus - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.EPIC_RANDOM_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.BOT_DISPLAY_STATUS._member_type_ (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)
- gui.battle_control.arena_info.arena_vos._PLAYER_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)