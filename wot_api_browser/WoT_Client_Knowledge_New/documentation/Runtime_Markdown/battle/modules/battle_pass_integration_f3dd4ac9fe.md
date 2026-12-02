# battle_pass_integration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_pass_integration
- **Objects:** 35
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_pass_integration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_pass_integration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_NAMES", 
    "BattlePassIntegrationBattleRoyale", 
    "BattlePassIntegrationComp7", 
    "BattlePassIntegrationComp7Base", 
    "BattlePassIntegrationComp7Light", 
    "BattlePassIntegrationEpicBattle", 
    "BattlePassIntegrationInterface", 
    "BattlePassIntegrationRandom", 
    "BpPointsSettings", 
    "NON_VEH_CD", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_BATTLEPASS_BY_GAMEMODE", 
    "absolute_import", 
    "copy", 
    "getAllIntergatedGameModes", 
    "getBattlePassByGameMode", 
    "namedtuple", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.ARENA_BONUS_TYPE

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

### battle_pass_integration.BattlePassIntegrationBattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_checkBattleRoyalePointsSequence", 
    "calculatePointsSettings", 
    "twinBonusType", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationBattleRoyale._checkBattleRoyalePointsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (points, thresholdTargetCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationBattleRoyale.calculatePointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BattlePassIntegrationBattleRoyale.validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationBattleRoyale"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_pass_integration.BattlePassIntegrationComp7

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationComp7Base"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationComp7Base

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "calculatePointsSettings"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationComp7Base.calculatePointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationComp7Base"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BattlePassIntegrationComp7Light

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationComp7Base"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationEpicBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "calculatePointsSettings", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationRandom"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationEpicBattle.calculatePointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationEpicBattle"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BattlePassIntegrationEpicBattle.validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationEpicBattle"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_pass_integration.BattlePassIntegrationInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "calculatePointsSettings", 
    "getTeamSize", 
    "validatePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationInterface.calculatePointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BattlePassIntegrationInterface.getTeamSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationInterface.validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationInterface"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_pass_integration.BattlePassIntegrationRandom

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "bonusType", 
    "bonusTypeName", 
    "calculatePointsSettings", 
    "getTeamSize", 
    "teamSize", 
    "validatePoints"
  ], 
  "bases": [
    "battle_pass_integration.BattlePassIntegrationInterface"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationRandom.calculatePointsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BattlePassIntegrationRandom.getTeamSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.BattlePassIntegrationRandom.validatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BattlePassIntegrationRandom"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_pass_integration.BpPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BpPointsSettings(vehTypeCompDescr, isWinner, rank)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isWinner", 
    "rank", 
    "vehTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BpPointsSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BpPointsSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings.isWinner

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings.rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.BpPointsSettings.vehTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_integration.BpPointsSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_pass_integration.NON_VEH_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_pass_integration.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_pass_integration.getAllIntergatedGameModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battle_pass_integration.getBattlePassByGameMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battle_pass_integration.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_pass_integration.BattlePassIntegrationEpicBattle - **INHERITS** -> battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationEpicBattle - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationEpicBattle.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationEpicBattle - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationEpicBattle.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom - **INHERITS** -> battle_pass_integration.BattlePassIntegrationInterface (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationRandom - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationRandom.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationRandom.getTeamSize (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationRandom - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationRandom.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationComp7 - **INHERITS** -> battle_pass_integration.BattlePassIntegrationComp7Base (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationBattleRoyale - **INHERITS** -> battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationBattleRoyale - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationBattleRoyale._checkBattleRoyalePointsSequence (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationBattleRoyale - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationBattleRoyale.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationBattleRoyale - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationBattleRoyale.validatePoints (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationComp7Base - **INHERITS** -> battle_pass_integration.BattlePassIntegrationRandom (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationComp7Base - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationComp7Base.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationComp7Light - **INHERITS** -> battle_pass_integration.BattlePassIntegrationComp7Base (Runtime class __bases__)
- battle_pass_integration - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_pass_integration.BattlePassIntegrationInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_pass_integration.BattlePassIntegrationInterface - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationInterface.calculatePointsSettings (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationInterface - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationInterface.getTeamSize (Runtime class dictionary)
- battle_pass_integration.BattlePassIntegrationInterface - **DECLARES_METHOD** -> battle_pass_integration.BattlePassIntegrationInterface.validatePoints (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_pass_integration.BpPointsSettings - **DECLARES_METHOD** -> battle_pass_integration.BpPointsSettings._make (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings - **DECLARES_PROPERTY** -> battle_pass_integration.BpPointsSettings.isWinner (Runtime property descriptor)
- battle_pass_integration.BpPointsSettings - **DECLARES_PROPERTY** -> battle_pass_integration.BpPointsSettings.rank (Runtime property descriptor)
- battle_pass_integration.BpPointsSettings - **DECLARES_METHOD** -> battle_pass_integration.BpPointsSettings._replace (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings - **DECLARES_METHOD** -> battle_pass_integration.BpPointsSettings._asdict (Runtime class dictionary)
- battle_pass_integration.BpPointsSettings - **DECLARES_PROPERTY** -> battle_pass_integration.BpPointsSettings.vehTypeCompDescr (Runtime property descriptor)
- battle_pass_integration.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)