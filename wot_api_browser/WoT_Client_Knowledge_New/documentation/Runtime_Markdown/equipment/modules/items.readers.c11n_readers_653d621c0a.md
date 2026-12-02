# items.readers.c11n_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers.c11n_readers
- **Objects:** 111
- **Updated:** 2026-12-02 11:20:15

## Objects

### items.readers.c11n_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/c11n_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "Any", 
    "ApplyArea", 
    "AttachmentXmlReader", 
    "BaseCustomizationItemXmlReader", 
    "CamouflageXmlReader", 
    "CustomizationDisplayType", 
    "CustomizationNamesToTypes", 
    "CustomizationType", 
    "CustomizationTypeNames", 
    "DEFAULT_GLOSS", 
    "DEFAULT_METALLIC", 
    "DEFAULT_QUEST_FINISH_TIME", 
    "DecalType", 
    "DecalXmlReader", 
    "Dict", 
    "EMPTY_ITEM_ID", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_LOAD_GLOSSARY", 
    "IS_UE_EDITOR", 
    "IS_WEB", 
    "InsigniaXmlReader", 
    "ItemTags", 
    "Math", 
    "ModificationType", 
    "ModificationXmlReader", 
    "PREFIX", 
    "PaintXmlReader", 
    "PersonalNumberXmlReader", 
    "ProjectionDecalFormTags", 
    "ProjectionDecalType", 
    "ProjectionDecalXmlReader", 
    "RENT_DEFAULT_BATTLES", 
    "ResMgr", 
    "SeasonType", 
    "SequenceXmlReader", 
    "SoftException", 
    "StatTrackerXmlReader", 
    "StyleXmlReader", 
    "Tuple", 
    "Type", 
    "TypeVar", 
    "_addEmptyItem", 
    "_itemType", 
    "_readDefault", 
    "_readFonts", 
    "_readItems", 
    "_readPriceGroups", 
    "_readProgression", 
    "_readProhibitedNumbers", 
    "_validateCamouflages", 
    "_validateStyles", 
    "absolute_import", 
    "c11n", 
    "cc", 
    "contextmanager", 
    "deepcopy", 
    "intern", 
    "iv", 
    "ix", 
    "lmap", 
    "nations", 
    "os", 
    "parseArenaBonusType", 
    "re", 
    "readCustomizationCacheFromXml", 
    "readEmissionParams", 
    "readEnum", 
    "readFlagEnum", 
    "readQuestProgression", 
    "readUTC", 
    "serializeToken", 
    "shared_components", 
    "storeChangedProperties", 
    "viewitems", 
    "viewvalues"
  ]
}

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.ApplyArea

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

### items.readers.c11n_readers.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ApplyArea"
}

### items.readers.c11n_readers.AttachmentXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

### items.readers.c11n_readers.AttachmentXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.AttachmentXmlReader"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.AttachmentXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.AttachmentXmlReader"
}

### items.readers.c11n_readers.BaseCustomizationItemXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseCustomizationItemXmlReader__readFilterNodeFromXml", 
    "_readClientOnlyFromXml", 
    "_readFromXml", 
    "readVehicleFilterFromXml"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.BaseCustomizationItemXmlReader._BaseCustomizationItemXmlReader__readFilterNodeFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, XML and Game Configuration

### items.readers.c11n_readers.BaseCustomizationItemXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.BaseCustomizationItemXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.BaseCustomizationItemXmlReader.readVehicleFilterFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### items.readers.c11n_readers.CamouflageXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml", 
    "getDefaultNationId"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.readers.c11n_readers.CamouflageXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.CamouflageXmlReader"
}

**Additional Topics:** Vehicle Customization, Client-Server Communication, Detection and Visibility

### items.readers.c11n_readers.CamouflageXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.CamouflageXmlReader"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.readers.c11n_readers.CamouflageXmlReader.getDefaultNationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.CamouflageXmlReader"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility

### items.readers.c11n_readers.CustomizationDisplayType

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

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.CustomizationType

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

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.DEFAULT_GLOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.509

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.readers.c11n_readers.DEFAULT_METALLIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.23

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.readers.c11n_readers.DecalType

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

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.DecalXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.DecalXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.DecalXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization

### items.readers.c11n_readers.DecalXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.DecalXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.Dict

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

### items.readers.c11n_readers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.Dict"
}

### items.readers.c11n_readers.EMPTY_ITEM_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### items.readers.c11n_readers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.c11n_readers.IS_LOAD_GLOSSARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.c11n_readers.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.c11n_readers.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.c11n_readers.InsigniaXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

### items.readers.c11n_readers.InsigniaXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.InsigniaXmlReader"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.InsigniaXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.InsigniaXmlReader"
}

### items.readers.c11n_readers.ItemTags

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

### items.readers.c11n_readers.ModificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CAMOUFLAGE_AGE", 
    "GLOSS", 
    "METALLIC", 
    "PAINT_AGE", 
    "PAINT_FADING", 
    "UNDEFINED", 
    "USE_NEW_WEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.c11n_readers.ModificationXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

### items.readers.c11n_readers.ModificationXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ModificationXmlReader"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.ModificationXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ModificationXmlReader"
}

### items.readers.c11n_readers.PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cust_progress_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### items.readers.c11n_readers.PaintXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml", 
    "_readUsage"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.PaintXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.PaintXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization

### items.readers.c11n_readers.PaintXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.PaintXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.PaintXmlReader._readUsage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.PaintXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.PersonalNumberXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

### items.readers.c11n_readers.PersonalNumberXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.PersonalNumberXmlReader"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.PersonalNumberXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.PersonalNumberXmlReader"
}

### items.readers.c11n_readers.ProjectionDecalFormTags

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

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.ProjectionDecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "POSITION", 
    "TAGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.ProjectionDecalXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.ProjectionDecalXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ProjectionDecalXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization

### items.readers.c11n_readers.ProjectionDecalXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ProjectionDecalXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.RENT_DEFAULT_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### items.readers.c11n_readers.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.readers.c11n_readers.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### items.readers.c11n_readers.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.readers.c11n_readers.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### items.readers.c11n_readers.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.ResMgr"
}

**Additional Topics:** Resources and Configuration

### items.readers.c11n_readers.SeasonType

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

### items.readers.c11n_readers.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.SeasonType"
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.SequenceXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readClientOnlyFromXml", 
    "_readFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

### items.readers.c11n_readers.SequenceXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.SequenceXmlReader"
}

**Additional Topics:** Client-Server Communication

### items.readers.c11n_readers.SequenceXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.SequenceXmlReader"
}

### items.readers.c11n_readers.SoftException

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

**Additional Topics:** Logging and Diagnostics

### items.readers.c11n_readers.StatTrackerXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_readClientOnlyFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.AttachmentXmlReader"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.c11n_readers.StatTrackerXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StatTrackerXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Physics and Movement

### items.readers.c11n_readers.StyleXmlReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_StyleXmlReader__outfitDeserializer", 
    "_StyleXmlReader__readItemFilterNodeFromXml", 
    "_StyleXmlReader__readOutfitSection", 
    "_readClientOnlyFromXml", 
    "_readFromXml", 
    "_readItemsFilterFromXml"
  ], 
  "bases": [
    "items.readers.c11n_readers.BaseCustomizationItemXmlReader"
  ]
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.StyleXmlReader._StyleXmlReader__readItemFilterNodeFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StyleXmlReader"
}

**Additional Topics:** Vehicle Customization, XML and Game Configuration

### items.readers.c11n_readers.StyleXmlReader._StyleXmlReader__readOutfitSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetId, section, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StyleXmlReader"
}

**Additional Topics:** Vehicle Customization, Resources and Configuration, XML and Game Configuration

### items.readers.c11n_readers.StyleXmlReader._readClientOnlyFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StyleXmlReader"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization

### items.readers.c11n_readers.StyleXmlReader._readFromXml

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StyleXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.StyleXmlReader._readItemsFilterFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.StyleXmlReader"
}

**Additional Topics:** Vehicle Customization

### items.readers.c11n_readers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.c11n_readers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.Tuple"
}

### items.readers.c11n_readers.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### items.readers.c11n_readers.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.Type"
}

### items.readers.c11n_readers.TypeVar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### items.readers.c11n_readers.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.c11n_readers.TypeVar"
}

### items.readers.c11n_readers._addEmptyItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCls, storage, itemSectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._itemType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._readDefault

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, xmlCtx, section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._readFonts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, xmlCtx, section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items.readers.c11n_readers._readItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, itemCls, xmlCtx, section, itemSectionName, storage, progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._readPriceGroups

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._readProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, xmlCtx, section, progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### items.readers.c11n_readers._readProhibitedNumbers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCls, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers._validateCamouflages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Security and Validation

### items.readers.c11n_readers._validateStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Security and Validation

### items.readers.c11n_readers.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items.readers.c11n_readers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.c11n_readers.lmap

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

**Additional Topics:** Client-Server Communication, Maps and Environment

### items.readers.c11n_readers.parseArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parsedBonusTypes, bonusTypes, arenaBonusTypeCap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### items.readers.c11n_readers.readCustomizationCacheFromXml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### items.readers.c11n_readers.readEmissionParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (target, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### items.readers.c11n_readers.readEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.readFlagEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.readQuestProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache, xmlCtx, section, sectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### items.readers.c11n_readers.readUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.serializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleId, group)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.c11n_readers.storeChangedProperties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### items.readers.c11n_readers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### items.readers.c11n_readers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- items.readers.c11n_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.c11n_readers.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- items.readers.c11n_readers.TypeVar - **DECLARES_METHOD** -> items.readers.c11n_readers.TypeVar._get_type_vars (Runtime class dictionary)
- items.readers.c11n_readers.DecalXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.DecalXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.DecalXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.DecalXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.DecalXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> items.customizations (Runtime module namespace reference)
- items.readers.c11n_readers.BaseCustomizationItemXmlReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.BaseCustomizationItemXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader._BaseCustomizationItemXmlReader__readFilterNodeFromXml (Runtime class dictionary)
- items.readers.c11n_readers.BaseCustomizationItemXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader.readVehicleFilterFromXml (Runtime class dictionary)
- items.readers.c11n_readers.BaseCustomizationItemXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.BaseCustomizationItemXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.ApplyArea - **DECLARES_METHOD** -> items.readers.c11n_readers.ApplyArea.getAppliedCount (Runtime class dictionary)
- items.readers.c11n_readers.AttachmentXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.AttachmentXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.AttachmentXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.AttachmentXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.AttachmentXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.readers.c11n_readers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.readers.c11n_readers.Dict - **DECLARES_METHOD** -> items.readers.c11n_readers.Dict._gorg (Runtime class dictionary)
- items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> items.readers.c11n_readers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- items.readers.c11n_readers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.readers.c11n_readers.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- items.readers.c11n_readers.Type - **DECLARES_METHOD** -> items.readers.c11n_readers.Type._gorg (Runtime class dictionary)
- items.readers.c11n_readers.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.SeasonType - **DECLARES_METHOD** -> items.readers.c11n_readers.SeasonType.fromArenaKind (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> Math (Runtime module namespace reference)
- items.readers.c11n_readers.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.c11n_readers.Tuple - **DECLARES_METHOD** -> items.readers.c11n_readers.Tuple._gorg (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> re (Runtime module namespace reference)
- items.readers.c11n_readers - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.readers.c11n_readers.PaintXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.PaintXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.PaintXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.PaintXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.PaintXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.PaintXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.PaintXmlReader._readUsage (Runtime class dictionary)
- items.readers.c11n_readers.SequenceXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.SequenceXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.SequenceXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.SequenceXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.SequenceXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.InsigniaXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.InsigniaXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.InsigniaXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.InsigniaXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.InsigniaXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.PersonalNumberXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.PersonalNumberXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.PersonalNumberXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.PersonalNumberXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.PersonalNumberXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.StyleXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.StyleXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StyleXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.StyleXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StyleXmlReader._readItemsFilterFromXml (Runtime class dictionary)
- items.readers.c11n_readers.StyleXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StyleXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.StyleXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StyleXmlReader._StyleXmlReader__readOutfitSection (Runtime class dictionary)
- items.readers.c11n_readers.StyleXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StyleXmlReader._StyleXmlReader__readItemFilterNodeFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ProjectionDecalXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.ProjectionDecalXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.ProjectionDecalXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ProjectionDecalXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.ProjectionDecalXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.readers.c11n_readers - **IMPORTS** -> items.components.c11n_components (Runtime module namespace reference)
- items.readers.c11n_readers.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.StatTrackerXmlReader - **INHERITS** -> items.readers.c11n_readers.AttachmentXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.StatTrackerXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.StatTrackerXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ModificationXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.ModificationXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.ModificationXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ModificationXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.ModificationXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.ModificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.ResMgr - **DECLARES_METHOD** -> items.readers.c11n_readers.ResMgr.isInCache (Runtime class dictionary)
- items.readers.c11n_readers.ResMgr - **DECLARES_METHOD** -> items.readers.c11n_readers.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.readers.c11n_readers.ResMgr - **DECLARES_METHOD** -> items.readers.c11n_readers.ResMgr.openSection (Runtime class dictionary)
- items.readers.c11n_readers.ResMgr - **DECLARES_METHOD** -> items.readers.c11n_readers.ResMgr.purge (Runtime class dictionary)
- items.readers.c11n_readers.ResMgr - **DECLARES_METHOD** -> items.readers.c11n_readers.ResMgr.addToCache (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> nations (Runtime module namespace reference)
- items.readers.c11n_readers.ProjectionDecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.c11n_readers.CamouflageXmlReader - **INHERITS** -> items.readers.c11n_readers.BaseCustomizationItemXmlReader (Runtime class __bases__)
- items.readers.c11n_readers.CamouflageXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.CamouflageXmlReader._readClientOnlyFromXml (Runtime class dictionary)
- items.readers.c11n_readers.CamouflageXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.CamouflageXmlReader._readFromXml (Runtime class dictionary)
- items.readers.c11n_readers.CamouflageXmlReader - **DECLARES_METHOD** -> items.readers.c11n_readers.CamouflageXmlReader.getDefaultNationId (Runtime class dictionary)
- items.readers.c11n_readers - **IMPORTS** -> os (Runtime module namespace reference)