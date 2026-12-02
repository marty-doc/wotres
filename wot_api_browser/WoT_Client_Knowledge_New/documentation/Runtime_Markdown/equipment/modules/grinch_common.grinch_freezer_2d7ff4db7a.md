# grinch_common.grinch_freezer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.grinch_freezer
- **Objects:** 32
- **Updated:** 2026-12-02 11:00:34

## Objects

### grinch_common.grinch_freezer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/grinch_freezer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EXPIRABLE_FREEZER_COMPONENT_NAME", 
    "FREEZER_COMPONENT_NAME", 
    "FREEZER_DAMAGE_TRACKER_COMPONENT_NAME", 
    "FREEZER_DEBUF_COMPONENT_NAME", 
    "FREEZER_KILL_TRACKER_COMPONENT_NAME", 
    "FREEZER_LOCK_ABILITIES_COMPONENT_NAME", 
    "IAttacked", 
    "_AttackersData", 
    "_FreezingConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### grinch_common.grinch_freezer.EXPIRABLE_FREEZER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_freezer.FREEZER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_freezer.FREEZER_DAMAGE_TRACKER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_damage_tracker

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.grinch_freezer.FREEZER_DEBUF_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_debuff

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_freezer.FREEZER_KILL_TRACKER_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_kill_tracker

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch_common.grinch_freezer.FREEZER_LOCK_ABILITIES_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_lock_abilities

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_freezer.IAttacked

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addAttacker", 
    "getAttackersData", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "iterAttackers", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_freezer.IAttacked.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.getAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.iterAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer.IAttacked.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer.IAttacked"
}

### grinch_common.grinch_freezer._AttackersData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AttackersData__attackers", 
    "_AttackersData__data", 
    "addAttacker", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "iterAttackers", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_freezer._AttackersData.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._AttackersData.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._AttackersData.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._AttackersData.iterAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._AttackersData.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._AttackersData.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._AttackersData"
}

### grinch_common.grinch_freezer._FreezingConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_FreezingConfig(freezingTime, freezeDuration, freezeDamage, debuffFactors, team)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "debuffFactors", 
    "freezeDamage", 
    "freezeDuration", 
    "freezingTime", 
    "team"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _FreezingConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _FreezingConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig.debuffFactors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig.freezeDamage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig.freezeDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig.freezingTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer._FreezingConfig.team

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_freezer.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch_common.grinch_freezer._FreezingConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_PROPERTY** -> grinch_common.grinch_freezer._FreezingConfig.freezingTime (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_METHOD** -> grinch_common.grinch_freezer._FreezingConfig._make (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_PROPERTY** -> grinch_common.grinch_freezer._FreezingConfig.freezeDuration (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_PROPERTY** -> grinch_common.grinch_freezer._FreezingConfig.debuffFactors (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_METHOD** -> grinch_common.grinch_freezer._FreezingConfig._replace (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_METHOD** -> grinch_common.grinch_freezer._FreezingConfig._asdict (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_PROPERTY** -> grinch_common.grinch_freezer._FreezingConfig.freezeDamage (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig - **DECLARES_PROPERTY** -> grinch_common.grinch_freezer._FreezingConfig.team (Runtime property descriptor)
- grinch_common.grinch_freezer._AttackersData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.getCurrentAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.addAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.iterAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.iterAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.hasAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData - **DECLARES_METHOD** -> grinch_common.grinch_freezer._AttackersData.removeAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.getCurrentAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.addAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.getAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.iterAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.iterAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.hasAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked - **DECLARES_METHOD** -> grinch_common.grinch_freezer.IAttacked.removeAttacker (Runtime class dictionary)