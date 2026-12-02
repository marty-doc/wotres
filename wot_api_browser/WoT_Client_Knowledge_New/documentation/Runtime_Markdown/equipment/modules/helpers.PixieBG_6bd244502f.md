# helpers.PixieBG

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.PixieBG
- **Objects:** 14
- **Updated:** 2026-12-02 11:18:11

## Objects

### helpers.PixieBG

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/PixieBG.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Pixie", 
    "PixieBG", 
    "absolute_import", 
    "functools", 
    "weakref", 
    "xrange"
  ]
}

### helpers.PixieBG.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.PixieBG.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.PixieBG.PixieBG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieBG.PixieBG.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

**Additional Topics:** Damage and Destruction

### helpers.PixieBG.PixieBG.enablePixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixie, turnOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.force

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBGRef, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.scale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.PixieBG.stopEmission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

**Additional Topics:** Missions and Objectives

### helpers.PixieBG.PixieBG.stopLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieBG.PixieBG"
}

### helpers.PixieBG.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- helpers.PixieBG - **IMPORTS** -> Pixie (Runtime module namespace reference)
- helpers.PixieBG.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieBG - **IMPORTS** -> functools (Runtime module namespace reference)
- helpers.PixieBG - **IMPORTS** -> weakref (Runtime module namespace reference)
- helpers.PixieBG.PixieBG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.onLoad (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.scale (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.force (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.enablePixie (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.clear (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.stopEmission (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.stopLoading (Runtime class dictionary)
- helpers.PixieBG.PixieBG - **DECLARES_METHOD** -> helpers.PixieBG.PixieBG.destroy (Runtime class dictionary)