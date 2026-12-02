# emission_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/emission_params
- **Objects:** 10
- **Updated:** 2026-12-02 10:58:55

## Objects

### emission_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/emission_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EmissionParams", 
    "absolute_import", 
    "getEmissionParams", 
    "namedtuple"
  ]
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EmissionParams(emissionTexture, emissionDeferredPower, emissionForwardPower)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "emissionDeferredPower", 
    "emissionForwardPower", 
    "emissionTexture"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text, Missions and Objectives, Graphics and Rendering

### emission_params.EmissionParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EmissionParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EmissionParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams.emissionDeferredPower

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams.emissionForwardPower

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Missions and Objectives

### emission_params.EmissionParams.emissionTexture

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "emission_params.EmissionParams"
}

**Additional Topics:** Localization and Text, Missions and Objectives, Graphics and Rendering

### emission_params.getEmissionParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### emission_params.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- emission_params.EmissionParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- emission_params.EmissionParams - **DECLARES_PROPERTY** -> emission_params.EmissionParams.emissionTexture (Runtime property descriptor)
- emission_params.EmissionParams - **DECLARES_METHOD** -> emission_params.EmissionParams._make (Runtime class dictionary)
- emission_params.EmissionParams - **DECLARES_PROPERTY** -> emission_params.EmissionParams.emissionDeferredPower (Runtime property descriptor)
- emission_params.EmissionParams - **DECLARES_METHOD** -> emission_params.EmissionParams._replace (Runtime class dictionary)
- emission_params.EmissionParams - **DECLARES_PROPERTY** -> emission_params.EmissionParams.emissionForwardPower (Runtime property descriptor)
- emission_params.EmissionParams - **DECLARES_METHOD** -> emission_params.EmissionParams._asdict (Runtime class dictionary)