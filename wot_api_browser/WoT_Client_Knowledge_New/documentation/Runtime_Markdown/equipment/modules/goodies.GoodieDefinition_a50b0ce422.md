# goodies.GoodieDefinition

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.GoodieDefinition
- **Objects:** 25
- **Updated:** 2026-12-02 11:00:05

## Objects

### goodies.GoodieDefinition

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/GoodieDefinition.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ExpirationCountException", 
    "GOODIE_STATE", 
    "GOODIE_VARIETY", 
    "Goodie", 
    "GoodieDefinition", 
    "OverLimitException", 
    "SoftException", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "time", 
    "viewvalues"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.ExpirationCountException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "counter", 
    "expirations", 
    "finishTime", 
    "isActive", 
    "isEffectFinished", 
    "isExpirable", 
    "isExpired", 
    "splitExpirations", 
    "state", 
    "toPdata", 
    "uid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.isEffectFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Visual Effects, Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.isExpirable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.splitExpirations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.Goodie.toPdata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.Goodie"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "apply", 
    "apply_delta", 
    "autostart", 
    "condition", 
    "counter", 
    "createDisabledGoodie", 
    "createGoodie", 
    "enabled", 
    "expireAfter", 
    "isActivatable", 
    "isCountable", 
    "isExpirable", 
    "isPastUseBy", 
    "isTimeLimited", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "uid", 
    "useby", 
    "value", 
    "variety"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resources, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.apply_delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.createDisabledGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counter, expirations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.createGoodie

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.isActivatable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.isCountable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.isExpirable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.isPastUseBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.GoodieDefinition.isTimeLimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieDefinition.GoodieDefinition"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.OverLimitException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.SoftException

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### goodies.GoodieDefinition.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, XML and Game Configuration

## Relationships

- goodies.GoodieDefinition.GoodieDefinition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.isExpirable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.isPastUseBy (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.isCountable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.isActivatable (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.isTimeLimited (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.apply (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.createDisabledGoodie (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.apply_delta (Runtime class dictionary)
- goodies.GoodieDefinition.GoodieDefinition - **DECLARES_METHOD** -> goodies.GoodieDefinition.GoodieDefinition.createGoodie (Runtime class dictionary)
- goodies.GoodieDefinition - **IMPORTS** -> time (Runtime module namespace reference)
- goodies.GoodieDefinition.ExpirationCountException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- goodies.GoodieDefinition.Goodie - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.toPdata (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.isExpirable (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.splitExpirations (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.isActive (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.isExpired (Runtime class dictionary)
- goodies.GoodieDefinition.Goodie - **DECLARES_METHOD** -> goodies.GoodieDefinition.Goodie.isEffectFinished (Runtime class dictionary)
- goodies.GoodieDefinition.OverLimitException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- goodies.GoodieDefinition.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)