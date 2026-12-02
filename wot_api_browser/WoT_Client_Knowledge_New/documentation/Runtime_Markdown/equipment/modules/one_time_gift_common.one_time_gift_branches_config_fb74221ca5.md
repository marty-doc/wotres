# one_time_gift_common.one_time_gift_branches_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift_common.one_time_gift_branches_config
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:17

## Objects

### one_time_gift_common.one_time_gift_branches_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/common/one_time_gift_common/one_time_gift_branches_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BRANCHES", 
    "BranchListType", 
    "OTG_BRANCHES_CONFIG_PATH", 
    "ResMgr", 
    "SoftException", 
    "_readConfig", 
    "absolute_import", 
    "g_oneTimeGiftBranchesCfg", 
    "getOneTimeGiftBranchesCfg", 
    "getVehicleType", 
    "loadOneTimeGiftBranchesCfg", 
    "makeVehicleTypeCompDescrByName", 
    "parseBranch", 
    "readOneTimeGiftBranchesConfig", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.BranchListType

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

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift_common.one_time_gift_branches_config.BranchListType"
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.OTG_BRANCHES_CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/item_defs/vehicles/common/one_time_gift_branches.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.SoftException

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

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config._readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.getOneTimeGiftBranchesCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### one_time_gift_common.one_time_gift_branches_config.loadOneTimeGiftBranchesCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### one_time_gift_common.one_time_gift_branches_config.parseBranch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branchSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### one_time_gift_common.one_time_gift_branches_config.readOneTimeGiftBranchesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- one_time_gift_common.one_time_gift_branches_config - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- one_time_gift_common.one_time_gift_branches_config - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift_common.one_time_gift_branches_config.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_branches_config.BranchListType - **DECLARES_METHOD** -> one_time_gift_common.one_time_gift_branches_config.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift_common.one_time_gift_branches_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)