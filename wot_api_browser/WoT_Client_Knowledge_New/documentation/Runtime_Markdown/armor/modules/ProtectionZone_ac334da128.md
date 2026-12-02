# ProtectionZone

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/ProtectionZone
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:02

## Objects

### ProtectionZone

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ProtectionZone.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "Math", 
    "ProtectionZone", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProtectionZone.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Maps and Environment

### ProtectionZone.ProtectionZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "bound", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_isActive"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProtectionZone.ProtectionZone.bound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ProtectionZone.ProtectionZone"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProtectionZone.ProtectionZone.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProtectionZone.ProtectionZone"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProtectionZone.ProtectionZone.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProtectionZone.ProtectionZone"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### ProtectionZone.ProtectionZone.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ProtectionZone.ProtectionZone"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

## Relationships

- ProtectionZone - **IMPORTS** -> Math (Runtime module namespace reference)
- ProtectionZone.ProtectionZone - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ProtectionZone.ProtectionZone - **DECLARES_METHOD** -> ProtectionZone.ProtectionZone.set_isActive (Runtime class dictionary)
- ProtectionZone.ProtectionZone - **DECLARES_METHOD** -> ProtectionZone.ProtectionZone.onLeaveWorld (Runtime class dictionary)
- ProtectionZone.ProtectionZone - **DECLARES_METHOD** -> ProtectionZone.ProtectionZone.onEnterWorld (Runtime class dictionary)
- ProtectionZone.ProtectionZone - **DECLARES_PROPERTY** -> ProtectionZone.ProtectionZone.bound (Runtime property descriptor)
- ProtectionZone - **IMPORTS** -> BigWorld (Runtime module namespace reference)