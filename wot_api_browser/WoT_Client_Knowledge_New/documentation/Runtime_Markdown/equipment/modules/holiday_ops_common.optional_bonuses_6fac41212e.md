# holiday_ops_common.optional_bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.optional_bonuses
- **Objects:** 9
- **Updated:** 2026-12-02 11:19:59

## Objects

### holiday_ops_common.optional_bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/optional_bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CurrentHOConstants", 
    "absolute_import", 
    "isToyBonusExists", 
    "isToyBonusesInSameGroupAlreadyPicked", 
    "mergeToys", 
    "updateBonusesInSameGroup", 
    "updateToyBonusCache", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.optional_bonuses.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.optional_bonuses.isToyBonusExists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusNode, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.optional_bonuses.isToyBonusesInSameGroupAlreadyPicked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusNode, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.optional_bonuses.mergeToys

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.optional_bonuses.updateBonusesInSameGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusNode, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.optional_bonuses.updateToyBonusCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusNode, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.optional_bonuses.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops_common.optional_bonuses.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops_common.optional_bonuses.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)