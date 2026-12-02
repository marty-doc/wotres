# holiday_ops.messenger.m_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.messenger.m_constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:19:49

## Objects

### holiday_ops.messenger.m_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/messenger/m_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ConstInjector", 
    "SCH_CLIENT_MSG_TYPE", 
    "absolute_import", 
    "m_constants"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.m_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.m_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.m_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### holiday_ops.messenger.m_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

## Relationships

- holiday_ops.messenger.m_constants - **IMPORTS** -> messenger.m_constants (Runtime module namespace reference)
- holiday_ops.messenger.m_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.m_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops.messenger.m_constants.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops.messenger.m_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops.messenger.m_constants.ConstInjector.inject (Runtime class dictionary)
- holiday_ops.messenger.m_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops.messenger.m_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)