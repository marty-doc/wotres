# weekly_quests_common.weekly_quests_schema

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/weekly_quests_common.weekly_quests_schema
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:49

## Objects

### weekly_quests_common.weekly_quests_schema

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/weekly_quests_common/weekly_quests_schema.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Configs", 
    "GameParamsSchema", 
    "WeeklyQuestsConfigModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "validate", 
    "weeklyQuestsSchema"
  ]
}

**Additional Topics:** Missions and Objectives

### weekly_quests_common.weekly_quests_schema.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### weekly_quests_common.weekly_quests_schema.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "weekly_quests_common.weekly_quests_schema.Configs"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### weekly_quests_common.weekly_quests_schema.GameParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Missions and Objectives

### weekly_quests_common.weekly_quests_schema.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weekly_quests_common.weekly_quests_schema.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives

### weekly_quests_common.weekly_quests_schema.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "weekly_quests_common.weekly_quests_schema.GameParamsSchema"
}

**Additional Topics:** Missions and Objectives

### weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "enabled", 
    "rerollTimeout"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Resources and Configuration

### weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives, Resources and Configuration

## Relationships

- weekly_quests_common.weekly_quests_schema - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- weekly_quests_common.weekly_quests_schema - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel - **DECLARES_METHOD** -> weekly_quests_common.weekly_quests_schema.WeeklyQuestsConfigModel._reprArgs (Runtime class dictionary)
- weekly_quests_common.weekly_quests_schema.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- weekly_quests_common.weekly_quests_schema.GameParamsSchema - **DECLARES_METHOD** -> weekly_quests_common.weekly_quests_schema.GameParamsSchema.getModel (Runtime class dictionary)
- weekly_quests_common.weekly_quests_schema.GameParamsSchema - **DECLARES_PROPERTY** -> weekly_quests_common.weekly_quests_schema.GameParamsSchema.gpKey (Runtime property descriptor)
- weekly_quests_common.weekly_quests_schema - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- weekly_quests_common.weekly_quests_schema.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- weekly_quests_common.weekly_quests_schema.Configs - **DECLARES_METHOD** -> weekly_quests_common.weekly_quests_schema.Configs._member_type_ (Runtime class dictionary)