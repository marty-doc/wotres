# epic_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/epic_constants
- **Objects:** 21
- **Updated:** 2026-12-02 10:58:55

## Objects

### epic_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/epic_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CATEGORIES_ORDER", 
    "CONST_CONTAINER", 
    "EPICS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX", 
    "EPIC_BATTLE_LEVEL_IMAGE_INDEX", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "EPIC_CHOICE_REWARD_OFFER_TOKENS", 
    "EPIC_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX", 
    "EPIC_OFFER_TOKEN_PREFIX", 
    "EPIC_OFFER_TYPES", 
    "EPIC_SELECT_BONUS_NAME", 
    "EPIC_SKILL_TOKEN_NAME", 
    "EPIC_TOKEN_PREFIX", 
    "FRONTLINE_BONUSES_ORDER", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LEVELUP_TOKEN_TEMPLATE", 
    "OFFER_TOKEN_PREFIX", 
    "SECTOR_EDGE_STATE", 
    "SlotCategories", 
    "absolute_import"
  ]
}

### epic_constants.CONST_CONTAINER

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

### epic_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "epic_constants.CONST_CONTAINER"
}

### epic_constants.EPICS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

free:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### epic_constants.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### epic_constants.EPIC_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

paid:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Store and Purchases

### epic_constants.EPIC_OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:epic:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### epic_constants.EPIC_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### epic_constants.EPIC_SKILL_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

abilityToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills

### epic_constants.EPIC_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epic:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### epic_constants.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### epic_constants.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### epic_constants.LEVELUP_TOKEN_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicmetagame:levelup:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### epic_constants.OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### epic_constants.SECTOR_EDGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DANGER", 
    "NONE", 
    "SAFE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### epic_constants.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- epic_constants.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- epic_constants.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- epic_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- epic_constants.CONST_CONTAINER - **DECLARES_METHOD** -> epic_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- epic_constants.SECTOR_EDGE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)