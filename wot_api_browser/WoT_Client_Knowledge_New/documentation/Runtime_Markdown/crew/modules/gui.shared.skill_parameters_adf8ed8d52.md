# gui.shared.skill_parameters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.skill_parameters
- **Objects:** 9
- **Updated:** 2026-12-02 11:17:08

## Objects

### gui.shared.skill_parameters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/skill_parameters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SKILLS", 
    "absolute_import", 
    "formatters", 
    "skills_packers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.skill_parameters.SKILLS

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

## Relationships

- gui.shared.skill_parameters - **IMPORTS** -> gui.shared.skill_parameters.skills_packers (Runtime module namespace reference)
- gui.shared.skill_parameters.SKILLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.skill_parameters.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.skill_parameters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.skill_parameters - **IMPORTS** -> gui.shared.skill_parameters.formatters (Runtime module namespace reference)