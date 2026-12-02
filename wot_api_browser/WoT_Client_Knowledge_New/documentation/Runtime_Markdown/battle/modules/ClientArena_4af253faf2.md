# ClientArena

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ClientArena
- **Objects:** 154
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientArena

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/ClientArena.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_UPDATE", 
    "ASPECT", 
    "ATTACK_REASON", 
    "ArenaType", 
    "AsyncEvent", 
    "AsyncScope", 
    "BONUS_CAPS", 
    "BattleModifiers", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CallableProviderType", 
    "ClientArena", 
    "CollisionResult", 
    "Dict", 
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "Event", 
    "Math", 
    "Plane", 
    "TeamBaseProvider", 
    "_ArenaVehiclesAwaiter", 
    "_BBCollider", 
    "_convertToList", 
    "_logger", 
    "absolute_import", 
    "arenaVScriptsConfig", 
    "assembler", 
    "defaultdict", 
    "division", 
    "g_playerEvents", 
    "logging", 
    "makeMultiPlanProvider", 
    "namedtuple", 
    "pickle", 
    "preprocessBotName", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "wg_async", 
    "wg_await", 
    "zlib"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ARENA_UPDATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AVATAR_READY", 
    "BASE_CAPTURED", 
    "BASE_POINTS", 
    "COMBAT_EQUIPMENT_USED", 
    "FLAG_STATE_CHANGED", 
    "FLAG_TEAMS", 
    "FOG_OF_WAR", 
    "INTERACTIVE_STATS", 
    "OWN_VEHICLE_INSIDE_RP", 
    "OWN_VEHICLE_LOCKED_FOR_RP", 
    "PERIOD", 
    "RADAR_INFO_RECEIVED", 
    "RESOURCE_POINT_STATE_CHANGED", 
    "SETTINGS", 
    "STATISTICS", 
    "SYNC_OBJECTS", 
    "SYNC_OBJECTS_DIFF", 
    "TEAM_KILLER", 
    "VEHICLE_ADDED", 
    "VEHICLE_DESCR", 
    "VEHICLE_KILLED", 
    "VEHICLE_LIST", 
    "VEHICLE_RECOVERED", 
    "VEHICLE_STATISTICS", 
    "VEHICLE_UPDATED", 
    "VIEW_POINTS"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ATTACK_REASON"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ATTACK_REASON"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### ClientArena.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### ClientArena.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.BattleModifiers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.CallableProviderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA", 
    "DEATH_ZONES", 
    "ENTITY", 
    "HANGAR", 
    "LOOT"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### ClientArena.ClientArena

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "DEFAULT_ARENA_WORLD_ID", 
    "NONE_POSITION", 
    "VEHICLES_AWAIT_TIMEOUT", 
    "_ClientArena__getArenaPlans", 
    "_ClientArena__onArenaSettingsUpdate", 
    "_ClientArena__onBaseCaptured", 
    "_ClientArena__onBasePointsUpdate", 
    "_ClientArena__onCombatEquipmentUsed", 
    "_ClientArena__onFlagStateChanged", 
    "_ClientArena__onFlagTeamsReceived", 
    "_ClientArena__onInteractiveStats", 
    "_ClientArena__onOwnVehicleInsideRP", 
    "_ClientArena__onOwnVehicleLockedForRP", 
    "_ClientArena__onPeriodInfoUpdate", 
    "_ClientArena__onRadarInfoReceived", 
    "_ClientArena__onResourcePointStateChanged", 
    "_ClientArena__onUpdate", 
    "_ClientArena__onViewPoints", 
    "_ClientArena__preprocessVehicleInfo", 
    "_ClientArena__setVehiclePosition", 
    "_ClientArena__setupBBColliders", 
    "addVehInfo", 
    "arenaInfo", 
    "arenaObserverInfo", 
    "awaitVehiclesAdded", 
    "collideWithArenaBB", 
    "collideWithSpaceBB", 
    "destroy", 
    "getArenaBB", 
    "getClosestPointOnArenaBB", 
    "getSpaceBB", 
    "getVehicleType", 
    "getVseContextInstance", 
    "hasBonusCap", 
    "hasFogOfWarHiddenVehicles", 
    "hasObservers", 
    "invalidateVehiclesPosition", 
    "isAvatarReady", 
    "isFogOfWarEnabled", 
    "isPointInsideArenaBB", 
    "period", 
    "periodAdditionalInfo", 
    "periodEndTime", 
    "periodLength", 
    "positions", 
    "registerArenaInfo", 
    "registerArenaObserverInfo", 
    "registerTeamInfo", 
    "runVsePlan", 
    "settings", 
    "startVsePlans", 
    "statistics", 
    "stopVsePlan", 
    "teamBasesData", 
    "teamInfo", 
    "unregisterArenaInfo", 
    "unregisterArenaObserverInfo", 
    "unregisterTeamInfo", 
    "update", 
    "updateFogOfWar", 
    "updateGameModeSpecificStats", 
    "updateTeamHealthPercent", 
    "updateVehicleInfo", 
    "updateVehicleIsAlive", 
    "updateVehicleIsAvatarReady", 
    "updateVehicleIsTeamKiller", 
    "updateVehiclesFrags", 
    "updateVehiclesList", 
    "updateVehiclesPosition", 
    "updateVehiclesTkills", 
    "vehicles", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__getArenaPlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onArenaSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ClientArena.ClientArena._ClientArena__onBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication

### ClientArena.ClientArena._ClientArena__onFlagStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onFlagTeamsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onInteractiveStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onOwnVehicleInsideRP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena._ClientArena__onOwnVehicleLockedForRP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena._ClientArena__onPeriodInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onRadarInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena._ClientArena__onResourcePointStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### ClientArena.ClientArena._ClientArena__onViewPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### ClientArena.ClientArena._ClientArena__preprocessVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables, Platform and System Integration

### ClientArena.ClientArena._ClientArena__setVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena._ClientArena__setupBBColliders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.addVehInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.arenaInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.arenaObserverInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.ClientArena.awaitVehiclesAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.collideWithArenaBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.collideWithSpaceBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### ClientArena.ClientArena.getArenaBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.getClosestPointOnArenaBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.getSpaceBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### ClientArena.ClientArena.hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.hasFogOfWarHiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.hasObservers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.ClientArena.invalidateVehiclesPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation, Vehicles

### ClientArena.ClientArena.isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### ClientArena.ClientArena.isFogOfWarEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.isPointInsideArenaBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.period

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.periodAdditionalInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.periodEndTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.periodLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.positions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.registerArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.registerArenaObserverInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaObserverInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.ClientArena.registerTeamInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.runVsePlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ClientArena.ClientArena.startVsePlans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.statistics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.stopVsePlan

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.teamBasesData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.teamInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.unregisterArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.unregisterArenaObserverInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaObserverInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.ClientArena.unregisterTeamInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.updateFogOfWar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fogOfWar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.updateGameModeSpecificStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.updateTeamHealthPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, percents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### ClientArena.ClientArena.updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables

### ClientArena.ClientArena.updateVehicleIsAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, compDescr, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehicleIsAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehicleIsTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehiclesFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, fragsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehiclesPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.updateVehiclesTkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, tkillsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena.ClientArena.viewPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### ClientArena.CollisionResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INSIDE", 
    "INTERSECTION", 
    "OUTSIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.Dict"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.EXT_DATA_MODIFIERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleModifiers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### ClientArena.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.Plane

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "intersectSegment", 
    "testPoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.Plane.intersectSegment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.Plane"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.Plane.testPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.Plane"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TeamBaseProvider(points, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "capturingStopped", 
    "invadersCnt", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TeamBaseProvider object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TeamBaseProvider object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider.capturingStopped

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider.invadersCnt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.TeamBaseProvider.points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._ArenaVehiclesAwaiter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onNewVehicleListReceived", 
    "_onVehicleAdded", 
    "_unsubscribe", 
    "destroy", 
    "set"
  ], 
  "bases": [
    "wg_async.AsyncEvent"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena._ArenaVehiclesAwaiter._onNewVehicleListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena._ArenaVehiclesAwaiter._onVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena._ArenaVehiclesAwaiter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ClientArena._ArenaVehiclesAwaiter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Vehicles

### ClientArena._ArenaVehiclesAwaiter.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientArena._BBCollider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_findClosestPointInside", 
    "_findClosestPointOutside", 
    "collide", 
    "getClosestPointOnBB", 
    "getMaxBounds", 
    "getMinBounds", 
    "isPointInsideBB"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider._findClosestPointInside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider._findClosestPointOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider.collide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider.getClosestPointOnBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider.getMaxBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider.getMinBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._BBCollider.isPointInsideBB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point3D)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena._BBCollider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._convertToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vec4)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### ClientArena.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientArena.defaultdict"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.g_playerEvents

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientArena.makeMultiPlanProvider

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.preprocessBotName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### ClientArena.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### ClientArena.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### ClientArena.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientArena.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- ClientArena.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ClientArena.defaultdict - **DECLARES_METHOD** -> ClientArena.defaultdict.copy (Runtime class dictionary)
- ClientArena.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent.set (Runtime class dictionary)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent.clear (Runtime class dictionary)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent._cancel (Runtime class dictionary)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent.is_set (Runtime class dictionary)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent.destroy (Runtime class dictionary)
- ClientArena.AsyncEvent - **DECLARES_METHOD** -> ClientArena.AsyncEvent.wait (Runtime class dictionary)
- ClientArena - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- ClientArena.Plane - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena.Plane - **DECLARES_METHOD** -> ClientArena.Plane.testPoint (Runtime class dictionary)
- ClientArena.Plane - **DECLARES_METHOD** -> ClientArena.Plane.intersectSegment (Runtime class dictionary)
- ClientArena - **IMPORTS** -> arena_vscript_config.config (Runtime module namespace reference)
- ClientArena.BONUS_CAPS - **DECLARES_METHOD** -> ClientArena.BONUS_CAPS.init (Runtime class dictionary)
- ClientArena.BONUS_CAPS - **DECLARES_METHOD** -> ClientArena.BONUS_CAPS.checkAny (Runtime class dictionary)
- ClientArena.BONUS_CAPS - **DECLARES_METHOD** -> ClientArena.BONUS_CAPS.get (Runtime class dictionary)
- ClientArena.BONUS_CAPS - **DECLARES_METHOD** -> ClientArena.BONUS_CAPS.check (Runtime class dictionary)
- ClientArena.BONUS_CAPS - **DECLARES_METHOD** -> ClientArena.BONUS_CAPS.checkAll (Runtime class dictionary)
- ClientArena - **IMPORTS** -> arena_component_system.client_arena_component_assembler (Runtime module namespace reference)
- ClientArena.ClientArena - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onResourcePointStateChanged (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.unregisterTeamInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.period (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehicleIsTeamKiller (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.addVehInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onRadarInfoReceived (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.teamBasesData (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateFogOfWar (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.statistics (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.invalidateVehiclesPosition (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehiclesFrags (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.hasObservers (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.runVsePlan (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.collideWithSpaceBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__setVehiclePosition (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.getVehicleType (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.isPointInsideArenaBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateTeamHealthPercent (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.getArenaBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.hasBonusCap (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehicleIsAvatarReady (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.isFogOfWarEnabled (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.awaitVehiclesAdded (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onOwnVehicleLockedForRP (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.registerArenaObserverInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__setupBBColliders (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.destroy (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.periodEndTime (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onPeriodInfoUpdate (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.arenaObserverInfo (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.getClosestPointOnArenaBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onInteractiveStats (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.positions (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.settings (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__getArenaPlans (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.arenaInfo (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.viewPoints (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__preprocessVehicleInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehiclesList (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehiclesTkills (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.collideWithArenaBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.unregisterArenaInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.getSpaceBB (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.registerTeamInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onCombatEquipmentUsed (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.startVsePlans (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onBasePointsUpdate (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehicleInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onViewPoints (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onBaseCaptured (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.registerArenaInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehicleIsAlive (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.update (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.getVseContextInstance (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onFlagTeamsReceived (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.teamInfo (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.unregisterArenaObserverInfo (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onArenaSettingsUpdate (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onFlagStateChanged (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateVehiclesPosition (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena._ClientArena__onOwnVehicleInsideRP (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.vehicles (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.hasFogOfWarHiddenVehicles (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.stopVsePlan (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.isAvatarReady (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_METHOD** -> ClientArena.ClientArena.updateGameModeSpecificStats (Runtime class dictionary)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.periodAdditionalInfo (Runtime property descriptor)
- ClientArena.ClientArena - **DECLARES_PROPERTY** -> ClientArena.ClientArena.periodLength (Runtime property descriptor)
- ClientArena.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- ClientArena.TeamBaseProvider - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- ClientArena.TeamBaseProvider - **DECLARES_PROPERTY** -> ClientArena.TeamBaseProvider.invadersCnt (Runtime property descriptor)
- ClientArena.TeamBaseProvider - **DECLARES_METHOD** -> ClientArena.TeamBaseProvider._make (Runtime class dictionary)
- ClientArena.TeamBaseProvider - **DECLARES_METHOD** -> ClientArena.TeamBaseProvider._replace (Runtime class dictionary)
- ClientArena.TeamBaseProvider - **DECLARES_PROPERTY** -> ClientArena.TeamBaseProvider.points (Runtime property descriptor)
- ClientArena.TeamBaseProvider - **DECLARES_METHOD** -> ClientArena.TeamBaseProvider._asdict (Runtime class dictionary)
- ClientArena.TeamBaseProvider - **DECLARES_PROPERTY** -> ClientArena.TeamBaseProvider.capturingStopped (Runtime property descriptor)
- ClientArena.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ClientArena.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- ClientArena.Dict - **DECLARES_METHOD** -> ClientArena.Dict._gorg (Runtime class dictionary)
- ClientArena.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena._BBCollider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider.collide (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider._findClosestPointOutside (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider.isPointInsideBB (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider.getMinBounds (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider._findClosestPointInside (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider.getClosestPointOnBB (Runtime class dictionary)
- ClientArena._BBCollider - **DECLARES_METHOD** -> ClientArena._BBCollider.getMaxBounds (Runtime class dictionary)
- ClientArena - **IMPORTS** -> Math (Runtime module namespace reference)
- ClientArena - **IMPORTS** -> logging (Runtime module namespace reference)
- ClientArena.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena.AsyncScope - **DECLARES_METHOD** -> ClientArena.AsyncScope.destroy (Runtime class dictionary)
- ClientArena.AsyncScope - **DECLARES_METHOD** -> ClientArena.AsyncScope.registerObject (Runtime class dictionary)
- ClientArena.CollisionResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientArena.ATTACK_REASON - **DECLARES_METHOD** -> ClientArena.ATTACK_REASON.getIndex (Runtime class dictionary)
- ClientArena.ATTACK_REASON - **DECLARES_METHOD** -> ClientArena.ATTACK_REASON.getValue (Runtime class dictionary)
- ClientArena - **IMPORTS** -> zlib (Runtime module namespace reference)
- ClientArena - **IMPORTS** -> weakref (Runtime module namespace reference)
- ClientArena - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ClientArena._ArenaVehiclesAwaiter - **INHERITS** -> wg_async.AsyncEvent (Runtime class __bases__)
- ClientArena._ArenaVehiclesAwaiter - **DECLARES_METHOD** -> ClientArena._ArenaVehiclesAwaiter._onVehicleAdded (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter - **DECLARES_METHOD** -> ClientArena._ArenaVehiclesAwaiter.set (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter - **DECLARES_METHOD** -> ClientArena._ArenaVehiclesAwaiter._onNewVehicleListReceived (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter - **DECLARES_METHOD** -> ClientArena._ArenaVehiclesAwaiter._unsubscribe (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter - **DECLARES_METHOD** -> ClientArena._ArenaVehiclesAwaiter.destroy (Runtime class dictionary)
- ClientArena - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- ClientArena - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- ClientArena.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- ClientArena.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.get (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.domain (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers._initFromConfig (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.getConstantsModification (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.getVehicleModification (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.retrieveDescr (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.id (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.haveScope (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.descr (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers._initFromDescr (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.haveDomain (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.scope (Runtime class dictionary)
- ClientArena.BattleModifiers - **DECLARES_METHOD** -> ClientArena.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- ClientArena - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- ClientArena - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ClientArena - **IMPORTS** -> Event (Runtime module namespace reference)