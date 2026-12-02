# gun_rotation_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gun_rotation_shared
- **Objects:** 14
- **Updated:** 2026-12-02 11:18:07

## Objects

### gun_rotation_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/gun_rotation_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "_clamp", 
    "absolute_import", 
    "calcGunPitchCorrection", 
    "calcPitchLimitsFromDesc", 
    "decodeAngleFromUint", 
    "decodeGunAngles", 
    "decodeRestrictedValueFromUint", 
    "division", 
    "encodeAngleToUint", 
    "encodeGunAngles", 
    "encodeRestrictedValueToUint", 
    "fabs", 
    "getLocalAimPoint", 
    "pi", 
    "round_py2_style_int"
  ]
}

### gun_rotation_shared._clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minBound, value, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.calcGunPitchCorrection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (turretYaw, turretPitch, gunJointPitch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.calcPitchLimitsFromDesc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.decodeAngleFromUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, bits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.decodeGunAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, pitchLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.decodeRestrictedValueFromUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, bits, minBound, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.encodeAngleToUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angle, bits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.encodeGunAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (yaw, pitch, pitchLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.encodeRestrictedValueToUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angle, bits, minBound, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.fabs

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

fabs(x)

Return the absolute value of the float x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.getLocalAimPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gun_rotation_shared.pi

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.14159265359

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gun_rotation_shared.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

## Relationships

- gun_rotation_shared - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gun_rotation_shared - **IMPORTS** -> Math (Runtime module namespace reference)