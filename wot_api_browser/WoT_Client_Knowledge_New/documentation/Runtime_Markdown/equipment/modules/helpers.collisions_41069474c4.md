# helpers.collisions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.collisions
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:13

## Objects

### helpers.collisions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/collisions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SegmentCollisionResultExt", 
    "absolute_import", 
    "namedtuple"
  ]
}

### helpers.collisions.SegmentCollisionResultExt

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SegmentCollisionResultExt object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SegmentCollisionResultExt object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt.compName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt.dist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt.hitAngleCos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.SegmentCollisionResultExt.matInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

**Additional Topics:** Localization and Text

### helpers.collisions.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.collisions.SegmentCollisionResultExt - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> helpers.collisions.SegmentCollisionResultExt.dist (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_METHOD** -> helpers.collisions.SegmentCollisionResultExt._make (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_METHOD** -> helpers.collisions.SegmentCollisionResultExt._replace (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_METHOD** -> helpers.collisions.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> helpers.collisions.SegmentCollisionResultExt.compName (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> helpers.collisions.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> helpers.collisions.SegmentCollisionResultExt.matInfo (Runtime property descriptor)