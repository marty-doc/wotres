# gui.battle_control.controllers.prefab_effects_availability_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.prefab_effects_availability_ctrl
- **Objects:** 23
- **Updated:** 2026-12-02 11:04:12

## Objects

### gui.battle_control.controllers.prefab_effects_availability_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prefab_effects_availability_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IArenaLoadController", 
    "PrefabEffectsAvailabilityController", 
    "_CAPS", 
    "absolute_import", 
    "prefabEffectsAvailabilitySchema", 
    "resetCachePrefabEffectsEnabledForBattle", 
    "setCachePrefabEffectsEnabledForBattle"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_onConfigModelUpdated", 
    "_pushValue", 
    "getControllerID", 
    "spaceLoadStarted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController._pushValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS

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

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.resetCachePrefabEffectsEnabledForBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prefab_effects_availability_ctrl.setCachePrefabEffectsEnabledForBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enabledForBattle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController._onConfigModelUpdated (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.PrefabEffectsAvailabilityController._pushValue (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.init (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.get (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.check (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.prefab_effects_availability_ctrl._CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.controllers.prefab_effects_availability_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)