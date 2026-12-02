# items.tankman_flags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.tankman_flags
- **Objects:** 7
- **Updated:** 2026-12-02 11:20:17

## Objects

### items.tankman_flags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/tankman_flags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TankmanFlags", 
    "absolute_import", 
    "packByte"
  ]
}

**Additional Topics:** Vehicles

### items.tankman_flags.TankmanFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DISABLE_FIRST_SKILL_RESET", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "HAS_BONUS_SKILLS_FLAG", 
    "HAS_FREE_SKILLS_FLAG", 
    "IS_FEMALE_FLAG", 
    "IS_PREMIUM_FLAG", 
    "MORE_FLAGS_FLAG", 
    "OFFSET_BEFORE_FLAGS", 
    "_len", 
    "extendedVehicleTypeID", 
    "firstSkillResetDisabled", 
    "fromCD", 
    "fromCDWithOffset", 
    "hasBonusSkills", 
    "hasFreeSkills", 
    "isFemale", 
    "isPremium", 
    "len", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankman_flags.TankmanFlags.fromCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compactDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankman_flags.TankmanFlags.fromCDWithOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compactDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankman_flags.TankmanFlags.len

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankman_flags.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankman_flags.TankmanFlags.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankman_flags.packByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- items.tankman_flags.TankmanFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankman_flags.TankmanFlags - **DECLARES_METHOD** -> items.tankman_flags.TankmanFlags.fromCD (Runtime class dictionary)
- items.tankman_flags.TankmanFlags - **DECLARES_METHOD** -> items.tankman_flags.TankmanFlags.fromCDWithOffset (Runtime class dictionary)
- items.tankman_flags.TankmanFlags - **DECLARES_PROPERTY** -> items.tankman_flags.TankmanFlags.len (Runtime property descriptor)
- items.tankman_flags.TankmanFlags - **DECLARES_METHOD** -> items.tankman_flags.TankmanFlags.pack (Runtime class dictionary)