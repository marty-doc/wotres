# one_time_gift_common.one_time_gift_token

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift_common.one_time_gift_token
- **Objects:** 24
- **Updated:** 2026-12-02 11:22:17

## Objects

### one_time_gift_common.one_time_gift_token

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDITIONAL_REWARD_BLOCKER", 
    "COLLECTOR_REWARD_BLOCKER", 
    "FULL_BRANCH_BLOCKER", 
    "LAUNCH_ID", 
    "NEWBIE_BRANCH_BLOCKER", 
    "PREFIX", 
    "RewardType", 
    "Token", 
    "WDR_BRANCH_BLOCKER", 
    "WDR_COMPENSATION_BLOCKER", 
    "_getVehicleName", 
    "absolute_import", 
    "generateBranchToken", 
    "getBranchString", 
    "isBranchToken", 
    "isOneTimeGiftToken", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

### one_time_gift_common.one_time_gift_token.ADDITIONAL_REWARD_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:additional_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### one_time_gift_common.one_time_gift_token.COLLECTOR_REWARD_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:collector_compensation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### one_time_gift_common.one_time_gift_token.FULL_BRANCH_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:full_list_branch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.LAUNCH_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

202612

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_token.NEWBIE_BRANCH_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:newbie_list_branch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "COLLECTOR_REWARD", 
    "FULL_BRANCH", 
    "NEWBIE_BRANCH", 
    "WDR_BRANCH", 
    "WDR_COMPENSATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy

### one_time_gift_common.one_time_gift_token.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_token.RewardType"
}

**Additional Topics:** Progression and Economy

### one_time_gift_common.one_time_gift_token.Token

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Token(prefix, branch, giftSummary)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branch", 
    "giftSummary", 
    "prefix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift_common.one_time_gift_token.Token._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Token object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Token object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token.branch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token.giftSummary

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token.prefix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.WDR_BRANCH_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:wdr_branch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.WDR_COMPENSATION_BLOCKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_202612:wdr_compensation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token._getVehicleName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### one_time_gift_common.one_time_gift_token.generateBranchToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardType, branch, isPlayerNewbie, giftSummary)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### one_time_gift_common.one_time_gift_token.getBranchString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### one_time_gift_common.one_time_gift_token.isBranchToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token, branch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### one_time_gift_common.one_time_gift_token.isOneTimeGiftToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### one_time_gift_common.one_time_gift_token.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- one_time_gift_common.one_time_gift_token - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- one_time_gift_common.one_time_gift_token.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_token.RewardType - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_token.RewardType._member_type_ (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_token.Token._make (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_token.Token._replace (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_PROPERTY** -> one_time_gift_common.one_time_gift_token.Token.prefix (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_token.Token._asdict (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_PROPERTY** -> one_time_gift_common.one_time_gift_token.Token.branch (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token.Token - **DECLARES_PROPERTY** -> one_time_gift_common.one_time_gift_token.Token.giftSummary (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token - **IMPORTS** -> typing (Runtime module namespace reference)