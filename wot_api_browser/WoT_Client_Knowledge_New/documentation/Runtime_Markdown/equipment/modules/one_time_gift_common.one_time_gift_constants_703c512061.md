# one_time_gift_common.one_time_gift_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift_common.one_time_gift_constants
- **Objects:** 23
- **Updated:** 2026-12-02 11:22:17

## Objects

### one_time_gift_common.one_time_gift_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/common/one_time_gift_common/one_time_gift_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BRANCHES", 
    "BRANCH_BY_REWARD", 
    "BranchListType", 
    "EVENT_NAME", 
    "Enum", 
    "LAUNCH_ID", 
    "MAX_OTG_VEH_LEVEL", 
    "MIN_OTG_VEH_LEVEL", 
    "OTG_BRANCHES_CONFIG_PATH", 
    "OTG_ERROR_CODES", 
    "OTG_GAME_PARAMS_KEY", 
    "RewardType", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "TechTreeBranch", 
    "absolute_import", 
    "namedtuple"
  ]
}

### one_time_gift_common.one_time_gift_constants.BranchListType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift_common.one_time_gift_constants.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.BranchListType"
}

### one_time_gift_common.one_time_gift_constants.EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers

### one_time_gift_common.one_time_gift_constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift_common.one_time_gift_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.Enum"
}

### one_time_gift_common.one_time_gift_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.Enum"
}

### one_time_gift_common.one_time_gift_constants.LAUNCH_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

202612

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.MAX_OTG_VEH_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.MIN_OTG_VEH_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.OTG_BRANCHES_CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/item_defs/vehicles/common/one_time_gift_branches.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### one_time_gift_common.one_time_gift_constants.OTG_ERROR_CODES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DISABLED", 
    "NOT_ACTIVE", 
    "NOT_AVAILABLE", 
    "NOT_OWNED", 
    "RENTED", 
    "REWARD_RECEIVED", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift_common.one_time_gift_constants.OTG_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.RewardType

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

### one_time_gift_common.one_time_gift_constants.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.RewardType"
}

**Additional Topics:** Progression and Economy

### one_time_gift_common.one_time_gift_constants.SENIORITY_AWARDS_RECEIVED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SeniorityAwards2026

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TechTreeBranch(branchId, vehCDs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branchId", 
    "vehCDs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TechTreeBranch object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TechTreeBranch object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch.branchId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch.vehCDs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **DECLARES_PROPERTY** -> one_time_gift_common.one_time_gift_constants.TechTreeBranch.branchId (Runtime property descriptor)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.TechTreeBranch._make (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.TechTreeBranch._replace (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.TechTreeBranch._asdict (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch - **DECLARES_PROPERTY** -> one_time_gift_common.one_time_gift_constants.TechTreeBranch.vehCDs (Runtime property descriptor)
- one_time_gift_common.one_time_gift_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.Enum - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.Enum._member_type_ (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.Enum - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.Enum._convert (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.RewardType - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.RewardType._member_type_ (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.BranchListType - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_constants.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.OTG_ERROR_CODES - **INHERITS** -> __builtin__.object (Runtime class __bases__)