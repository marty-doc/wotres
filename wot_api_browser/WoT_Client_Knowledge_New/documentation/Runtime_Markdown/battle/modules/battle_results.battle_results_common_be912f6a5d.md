# battle_results.battle_results_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results.battle_results_common
- **Objects:** 32
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results.battle_results_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results/battle_results_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_PASS_RESULTS", 
    "BATTLE_RESULTS", 
    "BadgesCommon", 
    "DeltaPacker", 
    "DictPacker", 
    "ENTRY_TYPE", 
    "FLAG_ACTION", 
    "MergeDictPacker", 
    "SimpleDictPacker", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "ValueReplayPacker", 
    "absolute_import", 
    "roundToInt"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon._getBadgeIDsFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon._packLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lenValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon._unpackLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon.getExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battle_results.battle_results_common.BadgesCommon.packPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon.selectedBadgesEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.BadgesCommon.unpackPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, initialOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.BadgesCommon"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DeltaPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DeltaPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DeltaPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DeltaPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DeltaPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checksum", 
    "getChecksum", 
    "getDefaultValue", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DictPacker.checksum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (metaData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_results.battle_results_common.DictPacker.getChecksum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### battle_results.battle_results_common.DictPacker.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.DictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.DictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.ENTRY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.FLAG_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "LOST", 
    "PICKED_UP_FROM_BASE", 
    "PICKED_UP_FROM_GROUND", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.MergeDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.MergeDictPacker.merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.MergeDictPacker.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.MergeDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.MergeDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.MergeDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.SimpleDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.SimpleDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.SimpleDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.SimpleDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.SimpleDictPacker"
}

**Additional Topics:** Equipment and Consumables

### battle_results.battle_results_common.ValueReplayPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.battle_results_common.ValueReplayPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.battle_results_common.ValueReplayPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results.battle_results_common.ValueReplayPacker"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_results.battle_results_common.roundToInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_results.battle_results_common.SimpleDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.SimpleDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.SimpleDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.SimpleDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.SimpleDictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.MergeDictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.MergeDictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.DeltaPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.DeltaPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DeltaPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.DeltaPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DeltaPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon._packLen (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon._unpackLen (Runtime class dictionary)
- battle_results.battle_results_common.BadgesCommon - **DECLARES_METHOD** -> battle_results.battle_results_common.BadgesCommon.getExtraInfo (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results.battle_results_common.DictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DictPacker.getDefaultValue (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DictPacker.getChecksum (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DictPacker.checksum (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DictPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.DictPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.DictPacker.pack (Runtime class dictionary)
- battle_results.battle_results_common.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.ValueReplayPacker.unpack (Runtime class dictionary)
- battle_results.battle_results_common.ValueReplayPacker - **DECLARES_METHOD** -> battle_results.battle_results_common.ValueReplayPacker.pack (Runtime class dictionary)