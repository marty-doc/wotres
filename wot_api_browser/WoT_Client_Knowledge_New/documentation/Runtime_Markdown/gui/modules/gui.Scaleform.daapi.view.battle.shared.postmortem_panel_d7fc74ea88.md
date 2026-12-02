# gui.Scaleform.daapi.view.battle.shared.postmortem_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.postmortem_panel
- **Objects:** 197
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/postmortem_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DeathCamEvent", 
    "DisplayableDogTag", 
    "FEEDBACK_EVENT_ID", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ICONS_SIZES", 
    "ISettingsCore", 
    "KillCamInfoMarkerType", 
    "LOG_CURRENT_EXCEPTION", 
    "PlayerDogTag", 
    "PostmortemPanel", 
    "PostmortemPanelMeta", 
    "R", 
    "UsersInfoHelper", 
    "VEHICLE_VIEW_STATE", 
    "Vehicle", 
    "WWISE", 
    "_ALLOWED_EQUIPMENT_DEATH_CODES", 
    "_ATTACK_REASON_CODE_TO_MSG", 
    "_BR_VEHICLE_SMALL_ICON_RES_PATH", 
    "_BasePostmortemPanel", 
    "_ENTITIES_POSTFIX", 
    "_POSTMORTEM_PANEL_SETTINGS_PATH", 
    "_SummaryPostmortemPanel", 
    "_VEHICLE_SMALL_ICON_RES_PATH", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "buildBadge", 
    "componentConfigAdapter", 
    "dependency", 
    "getIconResourceName", 
    "getSmallIconPath", 
    "int2roman", 
    "layoutComposer", 
    "logging", 
    "makeHtmlString", 
    "messages_panel_reader", 
    "normalizeHealthPercent", 
    "pack_component", 
    "typing", 
    "unpack_component", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromDict", 
    "getClanTag", 
    "getComponentByType", 
    "getNickName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getClanTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getNickName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ICONS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_PostmortemPanel__healthPercent", 
    "_PostmortemPanel__isColorBlind", 
    "_PostmortemPanel__isSimpleDeathCam", 
    "_PostmortemPanel__onKillCamStateChanged", 
    "_PostmortemPanel__onKillerDogCheat", 
    "_PostmortemPanel__onKillerDogTagSet", 
    "_PostmortemPanel__onMarkerDisplayChanged", 
    "_PostmortemPanel__onPostMortemSwitched", 
    "_PostmortemPanel__onRespawnBaseMoving", 
    "_PostmortemPanel__onSettingsChanged", 
    "_PostmortemPanel__onUsedComponentsUpdated", 
    "_PostmortemPanel__onVehicleStateUpdated", 
    "_PostmortemPanel__onVictimDogTagSet", 
    "_PostmortemPanel__playerInfo", 
    "_PostmortemPanel__setPlayerInfo", 
    "_PostmortemPanel__wasPostmortemInfoHidden", 
    "_addGameListeners", 
    "_buildDogTag", 
    "_deathAlreadySet", 
    "_deathInfoReceived", 
    "_dispose", 
    "_hasBonusCap", 
    "_isInPostmortem", 
    "_isPlayerVehicle", 
    "_makeKillerVO", 
    "_makeReasonInfo", 
    "_maxHealth", 
    "_onVehicleControlling", 
    "_populate", 
    "_preloadDTImages", 
    "_removeGameListeners", 
    "_setDeadReasonInfo", 
    "_setHealthPercent", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateVehicleInfo", 
    "changeCtrlMode", 
    "onDogTagKillerInPlaySound", 
    "onDogTagKillerOutPlaySound", 
    "onVictimDogTagInPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killCamState, totalSceneDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deadReasonInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, usedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._buildDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._deathInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._makeKillerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._makeReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deathInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._preloadDTImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._setDeadReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._setHealthPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._showOwnDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._showPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.changeCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "as_fadePostmortemPanelOutS", 
    "as_handleAsReplayS", 
    "as_hideComponentsS", 
    "as_movePostmortemPanelUpS", 
    "as_preloadComponentsS", 
    "as_resetPostmortemPositionS", 
    "as_setInDeathCamS", 
    "as_setPlayerInfoS", 
    "as_showKillerDogTagS", 
    "as_showVictimDogTagS", 
    "as_togglePostmortemInfoPanelS", 
    "onDogTagKillerInPlaySound", 
    "onDogTagKillerOutPlaySound", 
    "onVictimDogTagInPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BasePostmortemPanelMeta.BasePostmortemPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_fadePostmortemPanelOutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_handleAsReplayS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_hideComponentsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_movePostmortemPanelUpS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_preloadComponentsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_resetPostmortemPositionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_setInDeathCamS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInDeathCam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_setPlayerInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_showKillerDogTagS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, fadeOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_showVictimDogTagS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_togglePostmortemInfoPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onDogTagKillerInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onDogTagKillerOutPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onVictimDogTagInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.R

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BR_VEHICLE_SMALL_ICON_RES_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/battleRoyale/vehicles/{0}.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_addGameListeners", 
    "_deathInfo", 
    "_deathInfoReceived", 
    "_dispose", 
    "_getDevice", 
    "_messages", 
    "_onShowVehicleMessageByCode", 
    "_populate", 
    "_prepareMessage", 
    "_removeGameListeners", 
    "getDeathInfo", 
    "resetDeathInfo", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._deathInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._getDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._onShowVehicleMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._prepareMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel.getDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel.resetDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._ENTITIES_POSTFIX

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALLY_SELF", 
    "ENEMY_SELF", 
    "SELF_SUICIDE", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._POSTMORTEM_PANEL_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/postmortem_panel.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SummaryPostmortemPanel__getPostfixByKiller", 
    "_SummaryPostmortemPanel__onPostmortemSummaryReceived", 
    "_SummaryPostmortemPanel__prepareMessageFromSummary", 
    "_addGameListeners", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__getPostfixByKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__onPostmortemSummaryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postmortemSummaryEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__prepareMessageFromSummary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, deathReasonCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._VEHICLE_SMALL_ICON_RES_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/vehicle/small/{0}.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.buildBadge

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.getSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.layoutComposer

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF"
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.normalizeHealthPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.pack_component

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.postmortem_panel.unpack_component

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getClanTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.getNickName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DisplayableDogTag.fromDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._buildDogTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel._hasBonusCap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_control.dog_tag_composer.DogTagComposerInBattleSF (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.KillCamInfoMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._deathInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._prepareMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel.resetDeathInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel.getDeathInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._getDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel._onShowVehicleMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._BasePostmortemPanel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__onPostmortemSummaryReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__prepareMessageFromSummary (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel._SummaryPostmortemPanel__getPostfixByKiller (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> gui.doc_loaders.messages_panel_reader (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel._ENTITIES_POSTFIX - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.BasePostmortemPanelMeta.BasePostmortemPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_showVictimDogTagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onVictimDogTagInPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_preloadComponentsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onDogTagKillerOutPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_showKillerDogTagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_setPlayerInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_resetPostmortemPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.onDogTagKillerInPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_fadePostmortemPanelOutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_hideComponentsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_handleAsReplayS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_setInDeathCamS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_togglePostmortemInfoPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanelMeta.as_movePostmortemPanelUpS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent.EventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.DeathCamEvent.State (Runtime class dictionary)