# helpers.drr_scale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.drr_scale
- **Objects:** 12
- **Updated:** 2026-12-02 11:18:14

## Objects

### helpers.drr_scale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/drr_scale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DRR_EPSILON_VALUE", 
    "DRR_MAX_SCALE_VALUE", 
    "DRR_MAX_STEP_VALUE", 
    "DRR_MIN_SCALE_VALUE", 
    "PERCENT_MODIFIER", 
    "absolute_import", 
    "changeScaleByStep", 
    "decimal_round", 
    "division", 
    "getPercent", 
    "normalizeScale", 
    "stepDown", 
    "stepUp"
  ]
}

### helpers.drr_scale.DRR_EPSILON_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.04

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MAX_SCALE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MAX_STEP_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MIN_SCALE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.PERCENT_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.changeScaleByStep

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offset)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.drr_scale.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.drr_scale.getPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.drr_scale.normalizeScale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.drr_scale.stepDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.drr_scale.stepUp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.drr_scale - **IMPORTS** -> BigWorld (Runtime module namespace reference)