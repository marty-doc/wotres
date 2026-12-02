# grinch_common.cgf.freezing

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.freezing
- **Objects:** 38
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.freezing

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/freezing.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AwaitingFreezingComponent", 
    "CGF", 
    "ComponentProperty", 
    "GrinchFreezingConfigComponent", 
    "GrinchFreezingTriggerComponent", 
    "IAttacked", 
    "LOG_ERROR", 
    "Triggers", 
    "_AttackersData", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addAttacker", 
    "category", 
    "cleanup", 
    "domain", 
    "editorTitle", 
    "extractAttackers", 
    "getAttackersData", 
    "getCreationTime", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "isValid", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "grinch_common.grinch_freezer.IAttacked"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.extractAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCreationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.AwaitingFreezingComponent.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.GrinchFreezingConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "freezeDamage", 
    "freezingTime", 
    "getFactorFullData", 
    "ownerVehId", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### grinch_common.cgf.freezing.GrinchFreezingConfigComponent.getFactorFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.GrinchFreezingConfigComponent"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### grinch_common.cgf.freezing.GrinchFreezingTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.freezing.IAttacked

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

### grinch_common.cgf.freezing.IAttacked.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.getAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.iterAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch_common.cgf.freezing._AttackersData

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

### grinch_common.cgf.freezing._AttackersData.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.iterAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.freezing.GrinchFreezingConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.GrinchFreezingConfigComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.GrinchFreezingConfigComponent.getFactorFullData (Runtime class dictionary)
- grinch_common.cgf.freezing - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.freezing.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.freezing.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.freezing.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.freezing.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.freezing.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.freezing.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.freezing.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.freezing._AttackersData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.iterAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData - **DECLARES_METHOD** -> grinch_common.cgf.freezing._AttackersData.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.freezing.GrinchFreezingTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **INHERITS** -> grinch_common.grinch_freezer.IAttacked (Runtime class __bases__)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.extractAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.isValid (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.getCreationTime (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.cleanup (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.freezing.AwaitingFreezingComponent.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.iterAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked - **DECLARES_METHOD** -> grinch_common.cgf.freezing.IAttacked.removeAttacker (Runtime class dictionary)