# helpers.EffectMaterialCalculation

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/helpers.EffectMaterialCalculation
- **Objects:** 16
- **Updated:** 2026-12-02 11:18:10

## Objects

### helpers.EffectMaterialCalculation

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/EffectMaterialCalculation.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "DESTRUCTIBLE_MATKIND", 
    "DESTR_TYPE_STRUCTURE", 
    "IS_EDITOR", 
    "SurfaceMaterial", 
    "absolute_import", 
    "calcEffectMaterialIndex", 
    "calcSurfaceMaterialNearPoint", 
    "isDestructibleBroken", 
    "material_kinds", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.DESTRUCTIBLE_MATKIND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.DESTR_TYPE_STRUCTURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SurfaceMaterial(point, surfaceNormal, matKind, effectIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectIdx", 
    "matKind", 
    "point", 
    "surfaceNormal"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SurfaceMaterial object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SurfaceMaterial object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial.effectIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial.matKind

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial.point

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.SurfaceMaterial.surfaceNormal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.calcEffectMaterialIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matKind)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.calcSurfaceMaterialNearPoint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.isDestructibleBroken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chunkID, itemIndex, matKind, itemFilename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.EffectMaterialCalculation.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

## Relationships

- helpers.EffectMaterialCalculation - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_PROPERTY** -> helpers.EffectMaterialCalculation.SurfaceMaterial.surfaceNormal (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_PROPERTY** -> helpers.EffectMaterialCalculation.SurfaceMaterial.point (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_METHOD** -> helpers.EffectMaterialCalculation.SurfaceMaterial._make (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_METHOD** -> helpers.EffectMaterialCalculation.SurfaceMaterial._replace (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_METHOD** -> helpers.EffectMaterialCalculation.SurfaceMaterial._asdict (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_PROPERTY** -> helpers.EffectMaterialCalculation.SurfaceMaterial.effectIdx (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial - **DECLARES_PROPERTY** -> helpers.EffectMaterialCalculation.SurfaceMaterial.matKind (Runtime property descriptor)
- helpers.EffectMaterialCalculation - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- helpers.EffectMaterialCalculation - **IMPORTS** -> BigWorld (Runtime module namespace reference)