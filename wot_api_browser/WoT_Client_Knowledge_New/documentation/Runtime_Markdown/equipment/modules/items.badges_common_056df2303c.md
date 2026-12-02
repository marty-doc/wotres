# items.badges_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.badges_common
- **Objects:** 19
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.badges_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/badges_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Any", 
    "BadgesCommon", 
    "BadgesInfo", 
    "ExtraInfo", 
    "List", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import", 
    "struct"
  ]
}

### items.badges_common.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.badges_common.BadgesCommon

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

### items.badges_common.BadgesCommon._getBadgeIDsFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesCommon._packLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lenValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesCommon._unpackLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesCommon.getExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

**Additional Topics:** Localization and Text

### items.badges_common.BadgesCommon.packPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badgesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesCommon.selectedBadgesEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesCommon.unpackPlayerBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedData, initialOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesCommon"
}

### items.badges_common.BadgesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Tuple", 
    "__builtin__.tuple"
  ]
}

### items.badges_common.BadgesInfo._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.BadgesInfo"
}

### items.badges_common.ExtraInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.List", 
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.badges_common.ExtraInfo._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.ExtraInfo"
}

### items.badges_common.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.badges_common.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.List"
}

### items.badges_common.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.badges_common.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.badges_common.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.badges_common.Tuple"
}

## Relationships

- items.badges_common - **IMPORTS** -> struct (Runtime module namespace reference)
- items.badges_common.BadgesInfo - **INHERITS** -> typing.Tuple (Runtime class __bases__)
- items.badges_common.BadgesInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.badges_common.BadgesInfo - **DECLARES_METHOD** -> items.badges_common.BadgesInfo._gorg (Runtime class dictionary)
- items.badges_common.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.badges_common.Tuple - **DECLARES_METHOD** -> items.badges_common.Tuple._gorg (Runtime class dictionary)
- items.badges_common.ExtraInfo - **INHERITS** -> typing.List (Runtime class __bases__)
- items.badges_common.ExtraInfo - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.badges_common.ExtraInfo - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.badges_common.ExtraInfo - **DECLARES_METHOD** -> items.badges_common.ExtraInfo._gorg (Runtime class dictionary)
- items.badges_common.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.badges_common.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.badges_common.List - **DECLARES_METHOD** -> items.badges_common.List._gorg (Runtime class dictionary)
- items.badges_common.BadgesCommon - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon._packLen (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon._unpackLen (Runtime class dictionary)
- items.badges_common.BadgesCommon - **DECLARES_METHOD** -> items.badges_common.BadgesCommon.getExtraInfo (Runtime class dictionary)