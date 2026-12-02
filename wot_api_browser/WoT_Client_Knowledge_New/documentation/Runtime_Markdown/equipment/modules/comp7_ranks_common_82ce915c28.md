# comp7_ranks_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_ranks_common
- **Objects:** 26
- **Updated:** 2026-12-02 10:58:48

## Objects

### comp7_ranks_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/common/comp7_ranks_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "COMP7_UNDEFINED_DIVISION_ID", 
    "COMP7_UNDEFINED_DIVISION_SERIAL_IDX", 
    "COMP7_UNDEFINED_RANK_ID", 
    "Comp7Division", 
    "Comp7Rank", 
    "Comp7RanksConfig", 
    "Dict", 
    "EXTRA_RANK_TAG", 
    "FrozenSet", 
    "Interval", 
    "Optional", 
    "SoftException", 
    "Tuple", 
    "absolute_import", 
    "cached_property", 
    "cmp", 
    "division", 
    "total_ordering"
  ]
}

### comp7_ranks_common.COMP7_UNDEFINED_DIVISION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.COMP7_UNDEFINED_DIVISION_SERIAL_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.COMP7_UNDEFINED_RANK_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_ranks_common.Comp7Division

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7Division__compare", 
    "activityPointsPerBattle", 
    "dvsnID", 
    "hasRankInactivity", 
    "index", 
    "range", 
    "rank", 
    "ratingPointsPenalty", 
    "seasonPoints", 
    "serialIdx", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.Comp7Division._Comp7Division__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Comp7Division"
}

### comp7_ranks_common.Comp7Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "id", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.Comp7Rank.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_ranks_common.Comp7Rank"
}

### comp7_ranks_common.Comp7RanksConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "businessDayStartHour", 
    "divisions", 
    "eliteDivision", 
    "getActivityPointsForBattle", 
    "getDivisionByRating", 
    "getStartRatingForDivision", 
    "ranks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### comp7_ranks_common.Comp7RanksConfig.getActivityPointsForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank, divisionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### comp7_ranks_common.Comp7RanksConfig.getDivisionByRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, hasEliteEntitlement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_ranks_common.Comp7RanksConfig.getStartRatingForDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, divisionSerialIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Comp7RanksConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_ranks_common.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### comp7_ranks_common.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Dict"
}

### comp7_ranks_common.EXTRA_RANK_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

extra

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_ranks_common.FrozenSet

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
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### comp7_ranks_common.FrozenSet._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.FrozenSet"
}

### comp7_ranks_common.Interval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY", 
    "_Interval__compare"
  ], 
  "bases": [
    "intervals.Interval"
  ]
}

### comp7_ranks_common.Interval._Interval__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Interval"
}

### comp7_ranks_common.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_ranks_common.SoftException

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

**Additional Topics:** Logging and Diagnostics

### comp7_ranks_common.Tuple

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

### comp7_ranks_common.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_ranks_common.Tuple"
}

### comp7_ranks_common.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_ranks_common.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_ranks_common.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_ranks_common.Interval - **INHERITS** -> intervals.Interval (Runtime class __bases__)
- comp7_ranks_common.Interval - **DECLARES_METHOD** -> comp7_ranks_common.Interval._Interval__compare (Runtime class dictionary)
- comp7_ranks_common.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_ranks_common.Tuple - **DECLARES_METHOD** -> comp7_ranks_common.Tuple._gorg (Runtime class dictionary)
- comp7_ranks_common.Comp7Rank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Comp7Rank - **DECLARES_PROPERTY** -> comp7_ranks_common.Comp7Rank.index (Runtime property descriptor)
- comp7_ranks_common.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- comp7_ranks_common.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- comp7_ranks_common.Dict - **DECLARES_METHOD** -> comp7_ranks_common.Dict._gorg (Runtime class dictionary)
- comp7_ranks_common.Comp7Division - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Comp7Division - **DECLARES_METHOD** -> comp7_ranks_common.Comp7Division._Comp7Division__compare (Runtime class dictionary)
- comp7_ranks_common.FrozenSet - **INHERITS** -> __builtin__.frozenset (Runtime class __bases__)
- comp7_ranks_common.FrozenSet - **INHERITS** -> typing.AbstractSet (Runtime class __bases__)
- comp7_ranks_common.FrozenSet - **DECLARES_METHOD** -> comp7_ranks_common.FrozenSet._gorg (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_ranks_common.Comp7RanksConfig - **DECLARES_METHOD** -> comp7_ranks_common.Comp7RanksConfig.getStartRatingForDivision (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig - **DECLARES_METHOD** -> comp7_ranks_common.Comp7RanksConfig.getActivityPointsForBattle (Runtime class dictionary)
- comp7_ranks_common.Comp7RanksConfig - **DECLARES_METHOD** -> comp7_ranks_common.Comp7RanksConfig.getDivisionByRating (Runtime class dictionary)
- comp7_ranks_common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)