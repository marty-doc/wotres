# holiday_ops.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.constants
- **Objects:** 11
- **Updated:** 2026-12-02 11:18:27

## Objects

### holiday_ops.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CELEBRITY_QUEST_GROUP", 
    "CONST_CONTAINER", 
    "HO_RANDOM_RESOURCE", 
    "HolidayOpsGFNotificationTemplates", 
    "absolute_import"
  ]
}

### holiday_ops.constants.CELEBRITY_QUEST_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HOCelebrityQuest

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.constants.CONST_CONTAINER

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

### holiday_ops.constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.constants.CONST_CONTAINER"
}

### holiday_ops.constants.HO_RANDOM_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoRandomResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.constants.HolidayOpsGFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- holiday_ops.constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.constants.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.constants.HolidayOpsGFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)