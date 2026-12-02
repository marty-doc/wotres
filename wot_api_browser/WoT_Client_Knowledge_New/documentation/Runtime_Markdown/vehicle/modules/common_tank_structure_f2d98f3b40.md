# common_tank_structure

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicles
- **Identifier:** REPL://module/common_tank_structure
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:59

## Objects

### common_tank_structure

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/common_tank_structure.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "UNKNOWN_RESPAWN_ID", 
    "VehicleAppearanceCacheInfo", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### common_tank_structure.UNKNOWN_RESPAWN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### common_tank_structure.VehicleAppearanceCacheInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### common_tank_structure.VehicleAppearanceCacheInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.entityGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.health

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.outfitCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.respawnID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.VehicleAppearanceCacheInfo.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "common_tank_structure.VehicleAppearanceCacheInfo"
}

### common_tank_structure.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- common_tank_structure.VehicleAppearanceCacheInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> common_tank_structure.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> common_tank_structure.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_METHOD** -> common_tank_structure.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- common_tank_structure.VehicleAppearanceCacheInfo - **DECLARES_PROPERTY** -> common_tank_structure.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- common_tank_structure - **IMPORTS** -> CGF (Runtime module namespace reference)