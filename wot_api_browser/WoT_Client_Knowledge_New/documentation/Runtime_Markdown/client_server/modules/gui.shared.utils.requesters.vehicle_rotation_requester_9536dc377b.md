# gui.shared.utils.requesters.vehicle_rotation_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.vehicle_rotation_requester
- **Objects:** 19
- **Updated:** 2026-12-02 11:17:33

## Objects

### gui.shared.utils.requesters.vehicle_rotation_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/vehicle_rotation_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IVehicleRotationRequester", 
    "VehicleRotationRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getGroupNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isGroupLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isInfinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_groupLocks", 
    "_requestCache", 
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite", 
    "unlockedBy"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IVehicleRotationRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._groupLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getGroupNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isGroupLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isInfinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.unlockedBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

## Relationships

- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IVehicleRotationRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._groupLocks (Runtime property descriptor)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.VehicleRotationRequester.unlockedBy (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.IVehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_rotation_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_rotation_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)