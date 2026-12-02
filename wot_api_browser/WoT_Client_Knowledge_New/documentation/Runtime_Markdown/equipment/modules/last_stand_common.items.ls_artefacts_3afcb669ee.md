# last_stand_common.items.ls_artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand_common.items.ls_artefacts
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_common.items.ls_artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/common/last_stand_common/items/ls_artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DynComponentsGroupEquipment", 
    "LSEquipment", 
    "LSEquipmentVariant", 
    "TYPE_CHECKING", 
    "_xml", 
    "absolute_import", 
    "formatVehicleInfoString", 
    "namedtuple"
  ]
}

### last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "durationSeconds", 
    "dynComponentsGroups"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand_common.items.ls_artefacts.LSEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_fallbackVariant", 
    "_readConfig", 
    "_readVariant", 
    "equipmentItem", 
    "fallbackVariant", 
    "getVariant", 
    "usageCost", 
    "variantIdFormat", 
    "variants"
  ], 
  "bases": [
    "items.artefacts.DynComponentsGroupEquipment"
  ]
}

### last_stand_common.items.ls_artefacts.LSEquipment._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

**Additional Topics:** Resources and Configuration

### last_stand_common.items.ls_artefacts.LSEquipment._readVariant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment.fallbackVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipment.getVariant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipment"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LSEquipmentVariant(id, cooldownSeconds, durationSeconds, usageCost, equipmentItem, dynComponentsGroups)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownSeconds", 
    "durationSeconds", 
    "dynComponentsGroups", 
    "equipmentItem", 
    "id", 
    "usageCost"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LSEquipmentVariant object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LSEquipmentVariant object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.cooldownSeconds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.durationSeconds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.dynComponentsGroups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.equipmentItem

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.LSEquipmentVariant.usageCost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.items.ls_artefacts.LSEquipmentVariant"
}

### last_stand_common.items.ls_artefacts.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### last_stand_common.items.ls_artefacts.formatVehicleInfoString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fmtStr, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### last_stand_common.items.ls_artefacts.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand_common.items.ls_artefacts - **IMPORTS** -> items._xml (Runtime module namespace reference)
- last_stand_common.items.ls_artefacts.LSEquipment - **INHERITS** -> items.artefacts.DynComponentsGroupEquipment (Runtime class __bases__)
- last_stand_common.items.ls_artefacts.LSEquipment - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipment._readVariant (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipment - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipment.fallbackVariant (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipment - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipment.getVariant (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipment - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipment._readConfig (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment - **INHERITS** -> items.artefacts.Equipment (Runtime class __bases__)
- last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.DynComponentsGroupEquipment._readConfig (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.equipmentItem (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.usageCost (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.cooldownSeconds (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant._make (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.durationSeconds (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant._replace (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_METHOD** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant._asdict (Runtime class dictionary)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.id (Runtime property descriptor)
- last_stand_common.items.ls_artefacts.LSEquipmentVariant - **DECLARES_PROPERTY** -> last_stand_common.items.ls_artefacts.LSEquipmentVariant.dynComponentsGroups (Runtime property descriptor)