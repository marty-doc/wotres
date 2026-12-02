# items.components.c11n_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.c11n_components
- **Objects:** 181
- **Updated:** 2026-12-02 11:20:06

## Objects

### items.components.c11n_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/c11n_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 111, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "ApplyArea", 
    "AttachmentItem", 
    "AttachmentSize", 
    "AttachmentTags", 
    "BaseCustomizationItem", 
    "C11N_PROGRESS_LEVEL_IDX", 
    "C11N_PROGRESS_PROGRESS_IDX", 
    "C11N_PROGRESS_VALUE_IDX", 
    "CUSTOMIZATION_SLOTS_VEHICLE_PARTS", 
    "CamouflageItem", 
    "CamouflageTilingType", 
    "CustomizationCache", 
    "CustomizationDisplayType", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_QUEST_START_TIME", 
    "DEFAULT_SCALE_FACTOR_ID", 
    "DecalItem", 
    "DecalType", 
    "DecalTypeNames", 
    "EDITING_STYLE_REASONS", 
    "EMPTY_ITEM_ID", 
    "EditingStyleReason", 
    "EmissionParams", 
    "Font", 
    "HIDDEN_CAMOUFLAGE_ID", 
    "IS_EDITOR", 
    "InsigniaItem", 
    "ItemGroup", 
    "ItemTags", 
    "ItemsFilter", 
    "ItemsFilterNode", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_CAMOUFLAGE_PATTERN_SIZE", 
    "MAX_USERS_PROJECTION_DECALS", 
    "Math", 
    "ModificationItem", 
    "Options", 
    "PROJECTION_DECALS_SCALE_ID_VALUES", 
    "PaintItem", 
    "PersonalNumberItem", 
    "PriceGroup", 
    "ProgressForCustomization", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalItem", 
    "QuestProgressForCustomization", 
    "ReflectionMetaclass", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SLOT_TYPE_NAMES", 
    "SeasonType", 
    "SequenceItem", 
    "SoftException", 
    "StatTrackerItem", 
    "StyleItem", 
    "TYPE_CHECKING", 
    "Union", 
    "VehicleFilter", 
    "VehicleFilterNode", 
    "_Filter", 
    "_adjustProgression", 
    "_adjustSerialNumber", 
    "_validateApplyTo", 
    "_validateAttachment", 
    "_validateCamouflage", 
    "_validateDependencies", 
    "_validateItem", 
    "_validatePersonalNumber", 
    "_validateProgression", 
    "_validateProjectionDecal", 
    "_validateSerialNumber", 
    "_validateStyle", 
    "_validateStyleProgression", 
    "absolute_import", 
    "adjustToAllowedStatTrackerNumber", 
    "bisect", 
    "constructProgression", 
    "deepcopy", 
    "getAvailableDecalRegions", 
    "getAvailablePaintRegions", 
    "getAvailableSlotsCount", 
    "getItemSlotType", 
    "getSlotType", 
    "getVehicleAttachmentSlotParams", 
    "getVehicleProjectionDecalSlotParams", 
    "getVehicleSlotParams", 
    "isPersonalNumberAllowed", 
    "isVehicleHasSlots", 
    "items", 
    "itertools", 
    "lmap", 
    "lru_cache", 
    "operator", 
    "partial", 
    "reduce", 
    "shared_components", 
    "splitIntDescr", 
    "validateCustomizationEnabled", 
    "validateCustomizationTypeEnabled", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "allSlots", 
    "applyType", 
    "attachmentLogic", 
    "crashModelName", 
    "hangarModelName", 
    "itemType", 
    "leftModelName", 
    "modelName", 
    "rightModelName", 
    "rotatable", 
    "scalable", 
    "scaleFactorId", 
    "sequenceId", 
    "size"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentItem.rotatable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentItem.scalable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentItem.scaleFactorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.AttachmentItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.AttachmentTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "ROTATABLE", 
    "SCALABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.BaseCustomizationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_copy", 
    "allSlots", 
    "compactDescr", 
    "customizationDisplayType", 
    "description", 
    "filter", 
    "hasBattleEffect", 
    "i18n", 
    "id", 
    "isHiddenInUI", 
    "isProgressionRewindEnabled", 
    "isProgressive", 
    "isQuestsProgression", 
    "isRare", 
    "isStyleOnly", 
    "isUnique", 
    "isUnlocked", 
    "isVehicleBound", 
    "itemType", 
    "longDescriptionSpecial", 
    "makeIntDescr", 
    "matchVehicleType", 
    "maxNumber", 
    "name", 
    "parentGroup", 
    "priceGroup", 
    "priceGroupTags", 
    "progression", 
    "rarity", 
    "requiredToken", 
    "requiredTokenCount", 
    "season", 
    "shortDescriptionSpecial", 
    "tags", 
    "texture", 
    "userKey", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.hasBattleEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Visual Effects, Equipment and Consumables

### items.components.c11n_components.BaseCustomizationItem.isHiddenInUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isProgressionRewindEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isProgressive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isQuestsProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isRare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isStyleOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.isVehicleBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.makeIntDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.matchVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.userKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.BaseCustomizationItem.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.BaseCustomizationItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.C11N_PROGRESS_LEVEL_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.C11N_PROGRESS_PROGRESS_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.C11N_PROGRESS_VALUE_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.CamouflageItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "allSlots", 
    "compatibleParts", 
    "componentsCovering", 
    "emissionParams", 
    "glossMetallicSettings", 
    "invisibilityFactor", 
    "itemType", 
    "normalMapSettings", 
    "palettes", 
    "rotation", 
    "scales", 
    "styleId", 
    "tiling", 
    "tilingSettings"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_components.CamouflageTilingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ABSOLUTE", 
    "LEGACY", 
    "NONE", 
    "RANGE", 
    "RELATIVE", 
    "RELATIVEWITHFACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_components.CustomizationCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_CustomizationCache__questStyles", 
    "_CustomizationCache__victimStyles", 
    "adjustProgression", 
    "adjustSerialNumber", 
    "attachments", 
    "camouflages", 
    "customizationWithProgression", 
    "decals", 
    "defaultColors", 
    "defaultInsignias", 
    "defaultPlayerEmblems", 
    "fonts", 
    "getQuestProgressionStyles", 
    "getVictimStyles", 
    "insignias", 
    "isVehicleBound", 
    "itemGroupByProgressionBonusType", 
    "itemToPriceGroup", 
    "itemToQuestProgressionStyle", 
    "itemTypes", 
    "levels", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "projection_decals", 
    "sequences", 
    "splitByVehicleBound", 
    "stat_trackers", 
    "styles", 
    "topVehiclesByNation", 
    "validateOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.adjustProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.adjustSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, serialNumberStorage, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.getQuestProgressionStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.getVictimStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hunting, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.isVehicleBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.splitByVehicleBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsDict, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationCache.validateOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.CustomizationCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationDisplayType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.DEFAULT_QUEST_START_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### items.components.c11n_components.DEFAULT_SCALE_FACTOR_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.DecalItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "allSlots", 
    "canBeMirrored", 
    "emissionParams", 
    "itemType", 
    "type"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.DecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.EDITING_STYLE_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.EditingStyleReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.EmissionParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### items.components.c11n_components.Font

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "alphabet", 
    "compactDescr", 
    "id", 
    "itemType", 
    "mask", 
    "texture"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### items.components.c11n_components.Font.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.Font"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### items.components.c11n_components.HIDDEN_CAMOUFLAGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_components.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.InsigniaItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "allSlots", 
    "alphabet", 
    "atlas", 
    "canBeMirrored", 
    "itemType"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemPrototype", 
    "itemType", 
    "makeIntDescr", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemGroup.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ItemGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemGroup.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ItemGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemGroup.makeIntDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ItemGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemsFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "match"
  ], 
  "bases": [
    "items.components.c11n_components._Filter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemsFilter.match

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ItemsFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ItemsFilterNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "customizationDisplayType", 
    "ids", 
    "itemGroupNames", 
    "matchItem", 
    "tags", 
    "types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.c11n_components.ItemsFilterNode.matchItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ItemsFilterNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.c11n_components.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.c11n_components.MAX_CAMOUFLAGE_PATTERN_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_components.MAX_USERS_PROJECTION_DECALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.ModificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "allSlots", 
    "effects", 
    "getEffectValue", 
    "getToggleValue", 
    "itemType", 
    "useNewWear"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ModificationItem.getEffectValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ModificationItem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### items.components.c11n_components.ModificationItem.getToggleValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ModificationItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.Options

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.PaintItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "allSlots", 
    "color", 
    "getAmount", 
    "gloss", 
    "itemType", 
    "metallic", 
    "usageCosts"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.PaintItem.getAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.PaintItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.PersonalNumberItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PersonalNumberItem__prohibitedNumbers", 
    "allSlots", 
    "compatibleParts", 
    "digitsCount", 
    "fontInfo", 
    "getProhibitedNumbers", 
    "isMirrored", 
    "itemType", 
    "previewTexture", 
    "setProhibitedNumbers"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.PersonalNumberItem.getProhibitedNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.PersonalNumberItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.PersonalNumberItem.setProhibitedNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prohibitedNumbers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.PersonalNumberItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.PriceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compactDescr", 
    "id", 
    "itemType", 
    "name", 
    "notInShop", 
    "price", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.PriceGroup.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.PriceGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.ProgressForCustomization

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "autoGrantCount", 
    "autobound", 
    "bonusTypes", 
    "defaultLvl", 
    "levels", 
    "priceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.ProjectionDecalItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "allSlots", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "emissionParams", 
    "glossTexture", 
    "itemType", 
    "scaleFactorId"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.ProjectionDecalItem.canBeMirroredOnlyVertically

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ProjectionDecalItem"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.ProjectionDecalItem.canBeMirroredVertically

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.ProjectionDecalItem"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.QuestProgressForCustomization

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_groupTokens", 
    "getFinishTimes", 
    "getGroupTokens", 
    "getItemsForGroup", 
    "getLevel", 
    "getTotalCount", 
    "getUnlockedCount", 
    "getUnlocks", 
    "isEverythingUnlocked", 
    "isGroupConcurrent", 
    "isGroupKnown", 
    "iterateItems", 
    "styleId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getFinishTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getGroupTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getItemsForGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getUnlockedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.getUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.isEverythingUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.isGroupConcurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.isGroupKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.QuestProgressForCustomization.iterateItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.QuestProgressForCustomization"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.c11n_components.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.c11n_components.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### items.components.c11n_components.SLOT_TYPE_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECALS", 
    "EDITABLE_STYLE_DELETABLE", 
    "EFFECT", 
    "EMBLEM", 
    "FIXED", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "FIXED_PROJECTION_DECAL", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "PAINT", 
    "PROJECTION_DECAL", 
    "STAT_TRACKER", 
    "STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.SeasonType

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

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### items.components.c11n_components.SequenceItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "allSlots", 
    "itemType", 
    "sequenceName"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.c11n_components.StatTrackerItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_StatTrackerItem__prohibitedNumbers", 
    "adjustToAllowedNumber", 
    "allSlots", 
    "getProhibitedNumbers", 
    "itemType", 
    "setProhibitedNumbers", 
    "trackedStatistic"
  ], 
  "bases": [
    "items.components.c11n_components.AttachmentItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_components.StatTrackerItem.adjustToAllowedNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StatTrackerItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_components.StatTrackerItem.getProhibitedNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StatTrackerItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_components.StatTrackerItem.setProhibitedNumbers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prohibitedNumbers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StatTrackerItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_components.StyleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_changeableSlotTypes", 
    "_iteratePartsOutfit", 
    "_opPartsOutfit", 
    "addPartsToOutfit", 
    "allSlots", 
    "alternateItems", 
    "changePartsOutfitExceptGunInsignia", 
    "changeableSlotTypes", 
    "clearableSlotTypes", 
    "dependencies", 
    "dependenciesAncestors", 
    "hasContaineOutfitPart", 
    "hasDependent", 
    "is3D", 
    "isEditable", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionRewindEnabled", 
    "isRent", 
    "isVictim", 
    "isWithSerialNumber", 
    "itemType", 
    "itemsFilters", 
    "modelsSet", 
    "nonTankMaterials", 
    "outfits", 
    "questsProgression", 
    "removePartrsFromOutfit", 
    "rentCount", 
    "styleProgressions"
  ], 
  "bases": [
    "items.components.c11n_components.BaseCustomizationItem"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem._iteratePartsOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, intCDs, removeFromOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem._opPartsOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.addPartsToOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.changePartsOutfitExceptGunInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfitComponent, *intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.clearableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.hasContaineOutfitPart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.hasDependent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.StyleItem.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### items.components.c11n_components.StyleItem.isProgressionRewindEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### items.components.c11n_components.StyleItem.isVictim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.StyleItem.removePartrsFromOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.StyleItem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.VehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "match", 
    "matchVehicleType"
  ], 
  "bases": [
    "items.components.c11n_components._Filter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.VehicleFilter.match

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.VehicleFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.VehicleFilter.matchVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.VehicleFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.VehicleFilterNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "levels", 
    "match", 
    "matchVehicleType", 
    "nations", 
    "tags", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### items.components.c11n_components.VehicleFilterNode.match

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.VehicleFilterNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### items.components.c11n_components.VehicleFilterNode.matchVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components.VehicleFilterNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### items.components.c11n_components._Filter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "exclude", 
    "include", 
    "match"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components._Filter.match

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.c11n_components._Filter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components._adjustProgression

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### items.components.c11n_components._adjustSerialNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components._validateApplyTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateAttachment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, item, vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### items.components.c11n_components._validateDependencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, usedStyle, vehDescr, season)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName, item, season, tokens, vehType, styleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validatePersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, item, progressionStorage, vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### items.components.c11n_components._validateProjectionDecal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateSerialNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, item, serialNumberStorage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateStyle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Security and Validation

### items.components.c11n_components._validateStyleProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfit, usedStyle, progressionStorage, vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### items.components.c11n_components.adjustToAllowedStatTrackerNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### items.components.c11n_components.bisect

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.constructProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level=0, progress=, value=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### items.components.c11n_components.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.getAvailableDecalRegions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.getAvailablePaintRegions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### items.components.c11n_components.getAvailableSlotsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.getItemSlotType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.getSlotType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.getVehicleAttachmentSlotParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, vehicleSlotId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.getVehicleProjectionDecalSlotParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.getVehicleSlotParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.isPersonalNumberAllowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personalNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.isVehicleHasSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### items.components.c11n_components.lmap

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

### items.components.c11n_components.lru_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxsize=100, typed=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.splitIntDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### items.components.c11n_components.validateCustomizationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.validateCustomizationTypeEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, customizationType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### items.components.c11n_components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### items.components.c11n_components.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### items.components.c11n_components.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model

### items.components.c11n_components.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.components.c11n_components.StyleItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem.isVictim (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.is3D (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem.changePartsOutfitExceptGunInsignia (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.isLockedOnVehicle (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.changeableSlotTypes (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.isWithSerialNumber (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem.isItemInstallable (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem.addPartsToOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.clearableSlotTypes (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.hasDependent (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.isProgression (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.hasContaineOutfitPart (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem.removePartrsFromOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_PROPERTY** -> items.components.c11n_components.StyleItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem._opPartsOutfit (Runtime class dictionary)
- items.components.c11n_components.StyleItem - **DECLARES_METHOD** -> items.components.c11n_components.StyleItem._iteratePartsOutfit (Runtime class dictionary)
- items.components.c11n_components.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components._Filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components._Filter - **DECLARES_METHOD** -> items.components.c11n_components._Filter.match (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- items.components.c11n_components.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.components.c11n_components.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- items.components.c11n_components - **IMPORTS** -> operator (Runtime module namespace reference)
- items.components.c11n_components.CustomizationCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.adjustSerialNumber (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.getQuestProgressionStyles (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.isVehicleBound (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.splitByVehicleBound (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.getVictimStyles (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.adjustProgression (Runtime class dictionary)
- items.components.c11n_components.CustomizationCache - **DECLARES_METHOD** -> items.components.c11n_components.CustomizationCache.validateOutfit (Runtime class dictionary)
- items.components.c11n_components.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SeasonType - **DECLARES_METHOD** -> items.components.c11n_components.SeasonType.fromArenaKind (Runtime class dictionary)
- items.components.c11n_components - **IMPORTS** -> Math (Runtime module namespace reference)
- items.components.c11n_components.StatTrackerItem - **INHERITS** -> items.components.c11n_components.AttachmentItem (Runtime class __bases__)
- items.components.c11n_components.StatTrackerItem - **DECLARES_METHOD** -> items.components.c11n_components.StatTrackerItem.getProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.StatTrackerItem - **DECLARES_METHOD** -> items.components.c11n_components.StatTrackerItem.setProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.StatTrackerItem - **DECLARES_METHOD** -> items.components.c11n_components.StatTrackerItem.adjustToAllowedNumber (Runtime class dictionary)
- items.components.c11n_components.AttachmentSize - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ModificationItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ModificationItem - **DECLARES_METHOD** -> items.components.c11n_components.ModificationItem.getEffectValue (Runtime class dictionary)
- items.components.c11n_components.ModificationItem - **DECLARES_METHOD** -> items.components.c11n_components.ModificationItem.getToggleValue (Runtime class dictionary)
- items.components.c11n_components.CamouflageItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ItemsFilterNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemsFilterNode - **DECLARES_METHOD** -> items.components.c11n_components.ItemsFilterNode.matchItem (Runtime class dictionary)
- items.components.c11n_components.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ApplyArea - **DECLARES_METHOD** -> items.components.c11n_components.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.components.c11n_components.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.AttachmentItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.AttachmentItem - **DECLARES_PROPERTY** -> items.components.c11n_components.AttachmentItem.rotatable (Runtime property descriptor)
- items.components.c11n_components.AttachmentItem - **DECLARES_PROPERTY** -> items.components.c11n_components.AttachmentItem.scalable (Runtime property descriptor)
- items.components.c11n_components.AttachmentItem - **DECLARES_PROPERTY** -> items.components.c11n_components.AttachmentItem.scaleFactorId (Runtime property descriptor)
- items.components.c11n_components.DecalItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ProgressForCustomization - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.Font - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.Font - **DECLARES_PROPERTY** -> items.components.c11n_components.Font.compactDescr (Runtime property descriptor)
- items.components.c11n_components.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SLOT_TYPE_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.PersonalNumberItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.PersonalNumberItem - **DECLARES_METHOD** -> items.components.c11n_components.PersonalNumberItem.getProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.PersonalNumberItem - **DECLARES_METHOD** -> items.components.c11n_components.PersonalNumberItem.setProhibitedNumbers (Runtime class dictionary)
- items.components.c11n_components.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.SequenceItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.AttachmentTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.VehicleFilterNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.VehicleFilterNode - **DECLARES_METHOD** -> items.components.c11n_components.VehicleFilterNode.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.VehicleFilterNode - **DECLARES_METHOD** -> items.components.c11n_components.VehicleFilterNode.match (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.compactDescr (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem._copy (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.isRare (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.userString (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.userKey (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.isStyleOnly (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.description (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.makeIntDescr (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.name (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.isProgressive (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.hasBattleEffect (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.isUnique (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.isVehicleBound (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.longDescriptionSpecial (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.isQuestsProgression (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.isHiddenInUI (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.shortDescriptionSpecial (Runtime property descriptor)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_METHOD** -> items.components.c11n_components.BaseCustomizationItem.isUnlocked (Runtime class dictionary)
- items.components.c11n_components.BaseCustomizationItem - **DECLARES_PROPERTY** -> items.components.c11n_components.BaseCustomizationItem.isProgressionRewindEnabled (Runtime property descriptor)
- items.components.c11n_components - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.components.c11n_components.CamouflageTilingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ProjectionDecalItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ProjectionDecalItem - **DECLARES_PROPERTY** -> items.components.c11n_components.ProjectionDecalItem.canBeMirroredVertically (Runtime property descriptor)
- items.components.c11n_components.ProjectionDecalItem - **DECLARES_PROPERTY** -> items.components.c11n_components.ProjectionDecalItem.canBeMirroredOnlyVertically (Runtime property descriptor)
- items.components.c11n_components.PaintItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.PaintItem - **DECLARES_METHOD** -> items.components.c11n_components.PaintItem.getAmount (Runtime class dictionary)
- items.components.c11n_components.InsigniaItem - **INHERITS** -> items.components.c11n_components.BaseCustomizationItem (Runtime class __bases__)
- items.components.c11n_components.ItemsFilter - **INHERITS** -> items.components.c11n_components._Filter (Runtime class __bases__)
- items.components.c11n_components.ItemsFilter - **DECLARES_METHOD** -> items.components.c11n_components.ItemsFilter.match (Runtime class dictionary)
- items.components.c11n_components.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ReflectionMetaclass - **DECLARES_METHOD** -> items.components.c11n_components.ReflectionMetaclass.mro (Runtime class dictionary)
- items.components.c11n_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.components.c11n_components.ItemGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.ItemGroup - **DECLARES_METHOD** -> items.components.c11n_components.ItemGroup.makeIntDescr (Runtime class dictionary)
- items.components.c11n_components.ItemGroup - **DECLARES_PROPERTY** -> items.components.c11n_components.ItemGroup.id (Runtime property descriptor)
- items.components.c11n_components.ItemGroup - **DECLARES_PROPERTY** -> items.components.c11n_components.ItemGroup.compactDescr (Runtime property descriptor)
- items.components.c11n_components.EDITING_STYLE_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.PriceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.PriceGroup - **DECLARES_PROPERTY** -> items.components.c11n_components.PriceGroup.compactDescr (Runtime property descriptor)
- items.components.c11n_components - **IMPORTS** -> items (Runtime module namespace reference)
- items.components.c11n_components - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.components.c11n_components.VehicleFilter - **INHERITS** -> items.components.c11n_components._Filter (Runtime class __bases__)
- items.components.c11n_components.VehicleFilter - **DECLARES_METHOD** -> items.components.c11n_components.VehicleFilter.matchVehicleType (Runtime class dictionary)
- items.components.c11n_components.VehicleFilter - **DECLARES_METHOD** -> items.components.c11n_components.VehicleFilter.match (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getGroupTokens (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getFinishTimes (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getUnlockedCount (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getTotalCount (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.isGroupKnown (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getLevel (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getUnlocks (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.getItemsForGroup (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.isEverythingUnlocked (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.isGroupConcurrent (Runtime class dictionary)
- items.components.c11n_components.QuestProgressForCustomization - **DECLARES_METHOD** -> items.components.c11n_components.QuestProgressForCustomization.iterateItems (Runtime class dictionary)
- items.components.c11n_components - **IMPORTS** -> itertools (Runtime module namespace reference)
- items.components.c11n_components.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.c11n_components.EditingStyleReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)