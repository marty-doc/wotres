# arena_component_system.assembler_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.assembler_helper
- **Objects:** 110
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.assembler_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/assembler_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_CAP_COMPONENTS", 
    "AirdropsComponent", 
    "BattleRoyaleComponent", 
    "BerserkerEffectComponent", 
    "COMPONENT_ASSEMBLER", 
    "DestructibleEntitiesComponent", 
    "EpicBattleComponentAssembler", 
    "EpicRandomBattleComponentAssembler", 
    "ProtectionZoneComponent", 
    "SectorBaseArenaComponent", 
    "SectorsArenaComponent", 
    "StepRepairPointComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.AirdropsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "battleground.airdrops.Airdrops"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleComponent__battleRoyaleController", 
    "_BattleRoyaleComponent__sessionProvider", 
    "dailyBonusFactor", 
    "defeatedTeams", 
    "place", 
    "setBattleRoyalePlace", 
    "setDefeatedTeams"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent.dailyBonusFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent.defeatedTeams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent.place

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent.setBattleRoyalePlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BattleRoyaleComponent.setDefeatedTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defeatedTeams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BattleRoyaleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.BerserkerEffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BerserkerEffectComponent__APPEARANCE_COMPONENT_NAME", 
    "_BerserkerEffectComponent__addEffect", 
    "_BerserkerEffectComponent__destroyEffect", 
    "_BerserkerEffectComponent__dynObjectsCache", 
    "_BerserkerEffectComponent__getLoaders", 
    "_BerserkerEffectComponent__onEffectLoaded", 
    "_BerserkerEffectComponent__onEquipmentComponentUpdated", 
    "_BerserkerEffectComponent__onVehicleUpgradeFinished", 
    "_BerserkerEffectComponent__onVehicleUpgradeStarted", 
    "_BerserkerEffectComponent__sessionProvider", 
    "_initialize", 
    "deactivate"
  ], 
  "bases": [
    "battleground.components.AvatarRelatedComponent"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__addEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.BerserkerEffectComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addDestructibleEntity", 
    "destroy", 
    "destructibleEntities", 
    "getDestroyedEntityIds", 
    "getDestructibleEntity", 
    "getDestructibleEntityAndDestructibleIDByEntityID", 
    "getNearestDestructibleEntityID", 
    "getNumDestroyedEntities", 
    "getNumDestructibleEntities", 
    "getTotalRemainingHealthPercentage", 
    "removeDestructibleEntity", 
    "updateDestructibleEntityActiveState", 
    "updateDestructibleEntityDestructionState", 
    "updateDestructibleEntityFeedback", 
    "updateDestructibleEntityHealth"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.addDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.destructibleEntities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestroyedEntityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNearestDestructibleEntityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestroyedEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestructibleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.removeDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity, eventID, gunInstallationIndex, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity, newHealth, attackerID, attackReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.DestructibleEntitiesComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.assembler_helper.EpicBattleComponentAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.EpicBattleComponentAssembler.assembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.EpicBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.EpicBattleComponentAssembler.disassembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.EpicBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.assembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.disassembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.ProtectionZoneComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addProtectionZone", 
    "getOwningTeamForZone", 
    "getProtectionZoneById", 
    "isPlayerInProtectedZone", 
    "isProtectionZoneActive", 
    "playerInProtectedZone", 
    "protectionZones", 
    "removeProtectionZone", 
    "setProtectionZoneActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.addProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.getOwningTeamForZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.getProtectionZoneById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.isPlayerInProtectedZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.isProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.playerInProtectedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID, hasPlayerEntered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.protectionZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.removeProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.ProtectionZoneComponent.setProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.ProtectionZoneComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.SectorBaseArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState", 
    "addSectorBase", 
    "destroy", 
    "getBaseBySectorId", 
    "getCapturedBaseIDs", 
    "getCapturedSectorBaseIdsByLane", 
    "getDistanceToSectorBase", 
    "getNonCapturedSectorBaseIdsByLane", 
    "getNumCapturedBasesByLane", 
    "getNumNonCapturedActiveBasesByLane", 
    "getNumNonCapturedBasesByLane", 
    "getSectorBaseById", 
    "getSectorBasePlayerAction", 
    "getSectorForSectorBase", 
    "removeSectorBase", 
    "sectorBaseActiveStateChanged", 
    "sectorBaseCaptured", 
    "sectorBasePlayerAction", 
    "sectorBasePointsUpdated", 
    "sectorBases", 
    "stepSectorBasePlayerAction"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane, isCaptured)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.addSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getBaseBySectorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedBaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getDistanceToSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId, playerPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumCapturedBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBaseById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBasePlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorForSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.removeSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorBaseArenaComponent.stepSectorBasePlayerAction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_SectorsArenaComponent__activateWaypointsForPlayer", 
    "addSector", 
    "currentPlayerSectorId", 
    "destroy", 
    "getActiveWaypointSectorGroupForPlayer", 
    "getActiveWaypointSectorGroupForPlayerGroup", 
    "getAllSectorsForPlayerGroup", 
    "getClosestWayPointForSectorAndTeam", 
    "getNeighbouringSectorIdsByOwnSectorId", 
    "getSectorById", 
    "getSectorGroupById", 
    "getWayPointBorderMarkerRepetitionRules", 
    "playerGroups", 
    "playerSectorGroupChanged", 
    "removeSector", 
    "sectorGroups", 
    "sectors", 
    "setWayPointBorderMarkerRepetitionRules", 
    "updateSector", 
    "updateSectorTransitionTime"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.addSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.currentPlayerSectorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerGroupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getAllSectorsForPlayerGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getClosestWayPointForSectorAndTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID, arenaType, teamID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownSectorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getSectorById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getSectorGroupById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_component_system.assembler_helper.SectorsArenaComponent.playerGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.playerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed, physicalSector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.removeSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.sectorGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.sectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID, rule)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_component_system.assembler_helper.SectorsArenaComponent.updateSector

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.SectorsArenaComponent.updateSectorTransitionTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector, oldTime, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addStepRepairPoint", 
    "destroy", 
    "getClosestRepairPoint", 
    "getRepairPointPlayerAction", 
    "removeStepRepairPoint", 
    "repairPointPlayerActions", 
    "stepRepairPointActiveStateChanged", 
    "stepRepairPointPlayerAction", 
    "stepRepairPoints"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.addStepRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.assembler_helper.StepRepairPointComponent.getClosestRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.getRepairPointPlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.removeStepRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.repairPointPlayerActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointPlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.assembler_helper.StepRepairPointComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.assembler_helper.BattleRoyaleComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.BattleRoyaleComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BattleRoyaleComponent.setDefeatedTeams (Runtime class dictionary)
- arena_component_system.assembler_helper.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.BattleRoyaleComponent.dailyBonusFactor (Runtime property descriptor)
- arena_component_system.assembler_helper.BattleRoyaleComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BattleRoyaleComponent.setBattleRoyalePlace (Runtime class dictionary)
- arena_component_system.assembler_helper.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.BattleRoyaleComponent.place (Runtime property descriptor)
- arena_component_system.assembler_helper.BattleRoyaleComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.BattleRoyaleComponent.defeatedTeams (Runtime property descriptor)
- arena_component_system.assembler_helper.AirdropsComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.AirdropsComponent - **INHERITS** -> battleground.airdrops.Airdrops (Runtime class __bases__)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePointsUpdated (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedBaseIDs (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.stepSectorBasePlayerAction (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorForSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBases (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getSectorBaseById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.addSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getBaseBySectorId (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.removeSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseActiveStateChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.sectorBaseCaptured (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getNumCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorBaseArenaComponent.getDistanceToSectorBase (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestroyedEntityIds (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityHealth (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.addDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityActiveState (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestroyedEntities (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityFeedback (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNumDestructibleEntities (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getNearestDestructibleEntityID (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.destructibleEntities (Runtime property descriptor)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.DestructibleEntitiesComponent.removeDestructibleEntity (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.removeStepRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.StepRepairPointComponent.repairPointPlayerActions (Runtime property descriptor)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPoints (Runtime property descriptor)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.addStepRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.stepRepairPointActiveStateChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.getRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.assembler_helper.StepRepairPointComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.StepRepairPointComponent.getClosestRepairPoint (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.getProtectionZoneById (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.addProtectionZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.isPlayerInProtectedZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.setProtectionZoneActive (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.removeProtectionZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.playerInProtectedZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.ProtectionZoneComponent.protectionZones (Runtime property descriptor)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.getOwningTeamForZone (Runtime class dictionary)
- arena_component_system.assembler_helper.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ProtectionZoneComponent.isProtectionZoneActive (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getClosestWayPointForSectorAndTeam (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.removeSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getAllSectorsForPlayerGroup (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorsArenaComponent.sectorGroups (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.updateSectorTransitionTime (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorsArenaComponent.playerGroups (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.addSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorsArenaComponent.sectors (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getSectorById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.playerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.updateSector (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.assembler_helper.SectorsArenaComponent.currentPlayerSectorId (Runtime property descriptor)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.getSectorGroupById (Runtime class dictionary)
- arena_component_system.assembler_helper.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler - **INHERITS** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.assembler_helper.EpicRandomBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler - **INHERITS** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler (Runtime class __bases__)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.assembler_helper.EpicBattleComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.EpicBattleComponentAssembler - **DECLARES_METHOD** -> arena_component_system.assembler_helper.EpicBattleComponentAssembler.assembleComponents (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **INHERITS** -> battleground.components.AvatarRelatedComponent (Runtime class __bases__)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__addEffect (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent.deactivate (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._initialize (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded (Runtime class dictionary)
- arena_component_system.assembler_helper.BerserkerEffectComponent - **DECLARES_METHOD** -> arena_component_system.assembler_helper.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> arena_component_system.assembler_helper.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)