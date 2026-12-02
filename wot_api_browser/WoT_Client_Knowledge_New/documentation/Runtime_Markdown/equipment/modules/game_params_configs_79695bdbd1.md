# game_params_configs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/game_params_configs
- **Objects:** 4
- **Updated:** 2026-12-02 11:00:03

## Objects

### game_params_configs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/game_params_configs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_registerSchemas", 
    "absolute_import", 
    "armor_flashlight_common", 
    "armor_inspector_common", 
    "commendationsConfigSchema", 
    "getSchemaManager", 
    "hints_common", 
    "init", 
    "oitAvailabilitySchema", 
    "playerSatisfactionSchema", 
    "prefabEffectsAvailabilitySchema", 
    "renewable_subscription_common", 
    "typing", 
    "umgConfigSchema", 
    "umgEventsConfigSchema", 
    "umgMissionsConfigSchema", 
    "vehPlaylistsConfigSchema", 
    "weeklyQuestsSchema"
  ]
}

**Additional Topics:** Resources and Configuration

### game_params_configs._registerSchemas

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (schemaManager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### game_params_configs.getSchemaManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### game_params_configs.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- game_params_configs - **IMPORTS** -> armor_inspector_common (Runtime module namespace reference)
- game_params_configs - **IMPORTS** -> typing (Runtime module namespace reference)
- game_params_configs - **IMPORTS** -> armor_flashlight_common (Runtime module namespace reference)
- game_params_configs - **IMPORTS** -> renewable_subscription_common (Runtime module namespace reference)
- game_params_configs - **IMPORTS** -> hints_common (Runtime module namespace reference)