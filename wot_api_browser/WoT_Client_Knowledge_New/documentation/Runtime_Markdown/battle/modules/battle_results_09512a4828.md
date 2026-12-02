# battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results
- **Objects:** 26
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_TO_SM_TYPE_BATTLE_RESULT", 
    "BATTLE_PASS_RESULTS", 
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "MergeDictPacker", 
    "Meta", 
    "PATH_TO_CONFIG", 
    "POSSIBLE_TYPES", 
    "absolute_import", 
    "battle_results_common", 
    "battle_results_constants", 
    "battle_royale", 
    "frontline", 
    "g_config", 
    "getAllIntergatedGameModes", 
    "getBattleResultsNames", 
    "getBattleResultsSysMsgType", 
    "importlib", 
    "init", 
    "maps_training", 
    "packClientBattleResults", 
    "random", 
    "ranked", 
    "setBattleResultsConfig", 
    "unpackClientBattleResults", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.ARENA_BONUS_TYPE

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

**Additional Topics:** Equipment and Consumables

### battle_results.ENTRY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results.MergeDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.MergeDictPacker.merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.MergeDictPacker.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.MergeDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.MergeDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Meta__initDefaults", 
    "defaults", 
    "getDataByName", 
    "getDefaultValue", 
    "getDefaultValueByName", 
    "indexOf", 
    "meta", 
    "nameOf", 
    "names"
  ], 
  "bases": [
    "DictPackers.DictPacker"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta._Meta__initDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.getDataByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.getDefaultValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.indexOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.nameOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.Meta.names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.Meta"
}

**Additional Topics:** Equipment and Consumables

### battle_results.getAllIntergatedGameModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battle_results.getBattleResultsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_results.getBattleResultsSysMsgType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_results.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_results.packClientBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, bonusType, packingType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_results.setBattleResultsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_results.unpackClientBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_results.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_results - **IMPORTS** -> battle_results.random (Runtime module namespace reference)
- battle_results - **IMPORTS** -> battle_results.battle_royale (Runtime module namespace reference)
- battle_results - **IMPORTS** -> battle_results.ranked (Runtime module namespace reference)
- battle_results - **IMPORTS** -> importlib (Runtime module namespace reference)
- battle_results - **IMPORTS** -> battle_results.maps_training (Runtime module namespace reference)
- battle_results - **IMPORTS** -> battle_results.frontline (Runtime module namespace reference)
- battle_results.Meta - **INHERITS** -> DictPackers.DictPacker (Runtime class __bases__)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta._Meta__initDefaults (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.getDataByName (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.nameOf (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.indexOf (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.meta (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.names (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.defaults (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.getDefaultValueByName (Runtime class dictionary)
- battle_results.Meta - **DECLARES_METHOD** -> battle_results.Meta.getDefaultValue (Runtime class dictionary)
- battle_results - **IMPORTS** -> battle_results.battle_results_common (Runtime module namespace reference)
- battle_results.MergeDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.MergeDictPacker - **DECLARES_METHOD** -> battle_results.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.MergeDictPacker - **DECLARES_METHOD** -> battle_results.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.MergeDictPacker - **DECLARES_METHOD** -> battle_results.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.MergeDictPacker - **DECLARES_METHOD** -> battle_results.MergeDictPacker.pack (Runtime class dictionary)
- battle_results - **IMPORTS** -> battle_results.battle_results_constants (Runtime module namespace reference)