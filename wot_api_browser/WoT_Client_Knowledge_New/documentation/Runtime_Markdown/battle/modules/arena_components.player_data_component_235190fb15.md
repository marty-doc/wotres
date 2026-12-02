# arena_components.player_data_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_components.player_data_component
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_components.player_data_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/arena_components/player_data_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_SYNC_OBJECTS", 
    "BONUS_CAPS", 
    "ClientArenaComponent", 
    "Event", 
    "LOG_DEBUG_DEV", 
    "PLAYER_RANK", 
    "PlayerDataComponent", 
    "absolute_import", 
    "avatar_getter", 
    "player_ranks", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.ARENA_SYNC_OBJECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.BONUS_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.BONUS_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.BONUS_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.BONUS_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.BONUS_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.ClientArenaComponent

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

### arena_components.player_data_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.player_data_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_components.player_data_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.player_data_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_data_component.PLAYER_RANK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PLAYER_RANK.getPlayerRankByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PLAYER_RANK"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PlayerDataComponent__getPlayerGroups", 
    "_PlayerDataComponent__getPlayerRank", 
    "_PlayerDataComponent__onTeamRanksUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getTresholdForRanks", 
    "playerGroups", 
    "playerGroupsEnabled", 
    "playerIngameRanksEnabled", 
    "playerRank"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_data_component.PlayerDataComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.getPlayerGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.getPlayerGroupForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_data_component.PlayerDataComponent.getTresholdForRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.playerGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.playerGroupsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.playerIngameRanksEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.PlayerDataComponent.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_data_component.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_data_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- arena_components.player_data_component.PlayerDataComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_data_component.PlayerDataComponent.playerGroups (Runtime property descriptor)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.getTresholdForRanks (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_data_component.PlayerDataComponent.playerRank (Runtime property descriptor)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_data_component.PlayerDataComponent.playerGroupsEnabled (Runtime property descriptor)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.activate (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent.playerIngameRanksEnabled (Runtime class dictionary)
- arena_components.player_data_component.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank (Runtime class dictionary)
- arena_components.player_data_component.BONUS_CAPS - **DECLARES_METHOD** -> arena_components.player_data_component.BONUS_CAPS.init (Runtime class dictionary)
- arena_components.player_data_component.BONUS_CAPS - **DECLARES_METHOD** -> arena_components.player_data_component.BONUS_CAPS.checkAny (Runtime class dictionary)
- arena_components.player_data_component.BONUS_CAPS - **DECLARES_METHOD** -> arena_components.player_data_component.BONUS_CAPS.get (Runtime class dictionary)
- arena_components.player_data_component.BONUS_CAPS - **DECLARES_METHOD** -> arena_components.player_data_component.BONUS_CAPS.check (Runtime class dictionary)
- arena_components.player_data_component.BONUS_CAPS - **DECLARES_METHOD** -> arena_components.player_data_component.BONUS_CAPS.checkAll (Runtime class dictionary)
- arena_components.player_data_component - **IMPORTS** -> player_ranks (Runtime module namespace reference)
- arena_components.player_data_component.PLAYER_RANK - **DECLARES_METHOD** -> arena_components.player_data_component.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- arena_components.player_data_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_components.player_data_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.player_data_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_components.player_data_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.player_data_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_components.player_data_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.player_data_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_components.player_data_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.player_data_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_components.player_data_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.player_data_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_components.player_data_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_components.player_data_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)