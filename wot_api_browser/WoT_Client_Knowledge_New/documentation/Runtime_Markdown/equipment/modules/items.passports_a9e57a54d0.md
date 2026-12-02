# items.passports

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.passports
- **Objects:** 9
- **Updated:** 2026-12-02 11:20:14

## Objects

### items.passports

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/passports.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PassportCache", 
    "absolute_import", 
    "acceptOn", 
    "distinctFrom", 
    "invalidFemalePassportProducer", 
    "invalidMalePassportProducer", 
    "maxAttempts", 
    "passport_generator", 
    "typing", 
    "uniformIds"
  ]
}

### items.passports.PassportCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.list"
  ]
}

### items.passports.acceptOn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.distinctFrom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (old=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.invalidFemalePassportProducer

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.invalidMalePassportProducer

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.maxAttempts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (count=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.passport_generator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.passports.uniformIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.passports.PassportCache - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.passports - **IMPORTS** -> typing (Runtime module namespace reference)