# last_stand_common.ls_battle_feedback

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand_common.ls_battle_feedback
- **Objects:** 12
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_common.ls_battle_feedback

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/common/last_stand_common/ls_battle_feedback.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LSGameplayAction", 
    "LSGameplayActionID", 
    "absolute_import", 
    "namedtuple", 
    "packGameplayActionFeedback", 
    "unpackGameplayActionFeedback"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LSGameplayAction(value, targetID, id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "targetID", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LSGameplayAction object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LSGameplayAction object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayAction.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.LSGameplayActionID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EQUIPMENT_ACTIVATED", 
    "HEALTH_DRAINED_BY_PASSIVE_VAMPIRE", 
    "HEAL_BY_OBELISK", 
    "HEAL_BY_SELF_SITUATIONAL", 
    "MODULES_DAMAGE_BLOCKED", 
    "UNKNOWN", 
    "VEHICLE_REPAIR_INCOMING", 
    "VEHICLE_REPAIR_OUTCOMING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.packGameplayActionFeedback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (action)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand_common.ls_battle_feedback.unpackGameplayActionFeedback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- last_stand_common.ls_battle_feedback.LSGameplayActionID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_METHOD** -> last_stand_common.ls_battle_feedback.LSGameplayAction._make (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_PROPERTY** -> last_stand_common.ls_battle_feedback.LSGameplayAction.targetID (Runtime property descriptor)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_PROPERTY** -> last_stand_common.ls_battle_feedback.LSGameplayAction.value (Runtime property descriptor)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_METHOD** -> last_stand_common.ls_battle_feedback.LSGameplayAction._replace (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_METHOD** -> last_stand_common.ls_battle_feedback.LSGameplayAction._asdict (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction - **DECLARES_PROPERTY** -> last_stand_common.ls_battle_feedback.LSGameplayAction.id (Runtime property descriptor)