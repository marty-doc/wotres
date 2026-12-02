# dog_tags_common.config.validators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.config.validators
- **Objects:** 17
- **Updated:** 2026-12-02 10:58:52

## Objects

### dog_tags_common.config.validators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/config/validators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "DEDICATION_GRADES", 
    "RANKED_SKILL_GRADES", 
    "SKILL_GRADES", 
    "STARTING_COMPONENT_TYPES", 
    "TRIUMPH_GRADES", 
    "ValidateException", 
    "absolute_import", 
    "typing", 
    "validateBase", 
    "validateCommon", 
    "validateCoupled", 
    "validateDedication", 
    "validateDedicationUnlock", 
    "validateRankedSkill", 
    "validateSkill", 
    "validateStartingComponent", 
    "validateTriumph", 
    "validateTriumphMedal", 
    "validateViewType"
  ]
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.validators.DEDICATION_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.validators.RANKED_SKILL_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Resources and Configuration

### dog_tags_common.config.validators.SKILL_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Resources and Configuration

### dog_tags_common.config.validators.TRIUMPH_GRADES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration

### dog_tags_common.config.validators.ValidateException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CANNOT_BE_DEFAULT", 
    "DEFAULT_HIDDEN", 
    "DEFAULT_WRONG_GRADES", 
    "ERR_STR", 
    "HAS_GRADES", 
    "HAS_UNLOCK_KEY", 
    "PREFIX", 
    "SHOULD_BE_DEFAULT_OR_HAS_UNLOCK_KEY", 
    "STARTING_COMPONENT_INVALID_TYPE", 
    "STARTING_COMPONENT_NON_DEFAULT", 
    "STARTING_COMPONENT_WRONG_DATA", 
    "UNLOCK_KEY_AND_EXTERNAL_UNLOCK", 
    "WRONG_COUPLED_COMPONENT_ID", 
    "WRONG_NUMBER_OF_GRADES", 
    "WRONG_TYPE_VIEW_COMBINATION"
  ], 
  "bases": [
    "dog_tags_common.config.common.DogTagsException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateBase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateCommon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateCoupled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateDedication

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateDedicationUnlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateRankedSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateSkill

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateStartingComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateTriumph

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateTriumphMedal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Security and Validation

### dog_tags_common.config.validators.validateViewType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, viewType, purpose)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Security and Validation

## Relationships

- dog_tags_common.config.validators.ValidateException - **INHERITS** -> dog_tags_common.config.common.DogTagsException (Runtime class __bases__)
- dog_tags_common.config.validators - **IMPORTS** -> typing (Runtime module namespace reference)