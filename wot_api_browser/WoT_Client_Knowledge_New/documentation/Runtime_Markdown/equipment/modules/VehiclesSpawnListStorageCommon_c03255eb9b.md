# VehiclesSpawnListStorageCommon

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehiclesSpawnListStorageCommon
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:11

## Objects

### VehiclesSpawnListStorageCommon

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/VehiclesSpawnListStorageCommon.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "VehicleSpawnData", 
    "absolute_import", 
    "convertTuplesToVehicleSpawnData", 
    "convertVehicleSpawnDataToTuples", 
    "namedtuple"
  ]
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleSpawnData(vehicleCD, outfitCD)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "outfitCD", 
    "vehicleCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleSpawnData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleSpawnData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData.outfitCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.VehicleSpawnData.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehiclesSpawnListStorageCommon.VehicleSpawnData"
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.convertTuplesToVehicleSpawnData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tuples)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.convertVehicleSpawnDataToTuples

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spawnData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### VehiclesSpawnListStorageCommon.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- VehiclesSpawnListStorageCommon.VehicleSpawnData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehiclesSpawnListStorageCommon.VehicleSpawnData - **DECLARES_PROPERTY** -> VehiclesSpawnListStorageCommon.VehicleSpawnData.outfitCD (Runtime property descriptor)
- VehiclesSpawnListStorageCommon.VehicleSpawnData - **DECLARES_METHOD** -> VehiclesSpawnListStorageCommon.VehicleSpawnData._make (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData - **DECLARES_METHOD** -> VehiclesSpawnListStorageCommon.VehicleSpawnData._replace (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData - **DECLARES_METHOD** -> VehiclesSpawnListStorageCommon.VehicleSpawnData._asdict (Runtime class dictionary)
- VehiclesSpawnListStorageCommon.VehicleSpawnData - **DECLARES_PROPERTY** -> VehiclesSpawnListStorageCommon.VehicleSpawnData.vehicleCD (Runtime property descriptor)