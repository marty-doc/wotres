# gui.shared.skill_parameters.skills_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.skill_parameters.skills_packers
- **Objects:** 13
- **Updated:** 2026-12-02 11:17:08

## Objects

### gui.shared.skill_parameters.skills_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/skill_parameters/skills_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Color", 
    "MAX_SKILL_LEVEL", 
    "PerkImpactType", 
    "SKILLS", 
    "TYPE_CHECKING", 
    "_packBadRoadsKing", 
    "_packEnemyShotPredictor", 
    "_packGunnerRancorous", 
    "_parkSixthSense", 
    "absolute_import", 
    "formatters", 
    "g_skillPackers", 
    "packBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.Color

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BLACKREAL", 
    "BLUEBOOSTER", 
    "BLUETEAMKILLER", 
    "BOND", 
    "BROWN", 
    "CREAM", 
    "CRED", 
    "GOLD", 
    "GREEN", 
    "GREENBRIGHT", 
    "GREENDARK", 
    "ORANGE", 
    "PAR", 
    "PARSECONDARY", 
    "PARTERTIARY", 
    "PROM", 
    "RED", 
    "REDDARK", 
    "WHITE", 
    "WHITEORANGE", 
    "WHITEREAL", 
    "WHITESPANISH", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.Color._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.skills_packers.Color"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.PerkImpactType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NEUTRAL", 
    "POSITIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.PerkImpactType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.skills_packers.PerkImpactType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.SKILLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BROTHERHOOD", 
    "CAMOUFLAGE", 
    "COMMANDER_ENEMY_SHOT_PREDICTOR", 
    "COMMANDER_SIXTH_SENSE", 
    "COMMANDER_TUTOR", 
    "DRIVER_BAD_ROADS_KING", 
    "GUNNER_ARMORER", 
    "GUNNER_RANCOROUS", 
    "REPAIR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers._packBadRoadsKing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers._packEnemyShotPredictor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers._packGunnerRancorous

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers._parkSixthSense

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.skills_packers.packBase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descrArgs, skillLevel, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.skill_parameters.skills_packers.Color - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.Color - **DECLARES_METHOD** -> gui.shared.skill_parameters.skills_packers.Color._member_type_ (Runtime class dictionary)
- gui.shared.skill_parameters.skills_packers.PerkImpactType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.skill_parameters.skills_packers.PerkImpactType - **DECLARES_METHOD** -> gui.shared.skill_parameters.skills_packers.PerkImpactType._member_type_ (Runtime class dictionary)
- gui.shared.skill_parameters.skills_packers - **IMPORTS** -> gui.shared.skill_parameters.formatters (Runtime module namespace reference)
- gui.shared.skill_parameters.skills_packers.SKILLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)