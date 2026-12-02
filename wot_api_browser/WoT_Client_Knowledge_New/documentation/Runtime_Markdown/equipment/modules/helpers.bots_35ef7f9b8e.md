# helpers.bots

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.bots
- **Objects:** 16
- **Updated:** 2026-12-02 11:18:13

## Objects

### helpers.bots

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/bots.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BotNamingType", 
    "IS_DEVELOPMENT", 
    "LocalizableBotName", 
    "_BOT_MASTER_NAME_FORMAT", 
    "_DEV_PREFIX_FORMAT_CREW", 
    "_DEV_PREFIX_FORMAT_CUSTOM", 
    "_DEV_PREFIX_FORMAT_VEHICLE", 
    "_NAME_FORMAT_CREW", 
    "_NAME_FORMAT_CREW_WINBACK", 
    "_WINBACK_ENGLISH_CREW_CODES", 
    "_removeSpecialSymbols", 
    "absolute_import", 
    "getLanguageCode", 
    "i18n", 
    "preprocessBotName", 
    "tankmen", 
    "unicodedata", 
    "vehicles"
  ]
}

### helpers.bots.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic

### helpers.bots.BotNamingType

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

### helpers.bots.BotNamingType.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.bots.BotNamingType"
}

### helpers.bots.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### helpers.bots.LocalizableBotName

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

### helpers.bots.LocalizableBotName.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (namingType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.bots.LocalizableBotName"
}

### helpers.bots.LocalizableBotName.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.bots.LocalizableBotName"
}

### helpers.bots._BOT_MASTER_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

 ({0})

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.bots._DEV_PREFIX_FORMAT_CREW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0}_{1}_{2} 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills

### helpers.bots._DEV_PREFIX_FORMAT_CUSTOM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[{0}] 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### helpers.bots._DEV_PREFIX_FORMAT_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[{0}] 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### helpers.bots._NAME_FORMAT_CREW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:{0} {1}:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills

### helpers.bots._removeSpecialSymbols

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unicodeStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.bots.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.bots.preprocessBotName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

## Relationships

- helpers.bots - **IMPORTS** -> unicodedata (Runtime module namespace reference)
- helpers.bots.BotNamingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.bots.BotNamingType - **DECLARES_METHOD** -> helpers.bots.BotNamingType.parse (Runtime class dictionary)
- helpers.bots - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- helpers.bots.LocalizableBotName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.bots.LocalizableBotName - **DECLARES_METHOD** -> helpers.bots.LocalizableBotName.parse (Runtime class dictionary)
- helpers.bots.LocalizableBotName - **DECLARES_METHOD** -> helpers.bots.LocalizableBotName.create (Runtime class dictionary)
- helpers.bots - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- helpers.bots - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)