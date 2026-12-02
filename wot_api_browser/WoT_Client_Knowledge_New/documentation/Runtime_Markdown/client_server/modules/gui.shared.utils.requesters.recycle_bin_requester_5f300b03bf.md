# gui.shared.utils.requesters.recycle_bin_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.recycle_bin_requester
- **Objects:** 40
- **Updated:** 2026-12-02 11:17:32

## Objects

### gui.shared.utils.requesters.recycle_bin_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/recycle_bin_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IRecycleBinRequester", 
    "RESTORE_VEHICLE_TYPE", 
    "RecycleBinRequester", 
    "VehicleRestoreInfo", 
    "_VehicleRestoreInfo", 
    "absolute_import", 
    "namedtuple", 
    "time_utils", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invID, maxDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehicleRestoreInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, restoreDuration, restoreCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehiclesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.recycleBin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.vehiclesBuffer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.RESTORE_VEHICLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTION", 
    "PREMIUM"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_requestCache", 
    "getTankman", 
    "getTankmen", 
    "getVehicleRestoreInfo", 
    "getVehiclesIntCDs", 
    "recycleBin", 
    "vehiclesBuffer"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRecycleBinRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invID, maxDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehicleRestoreInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, restoreDuration, restoreCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehiclesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.recycleBin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.vehiclesBuffer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleRestoreInfo__getTimeGone", 
    "getRestoreCooldownTimeLeft", 
    "getRestoreTimeLeft", 
    "isInCooldown", 
    "isLimited", 
    "isRestorePossible", 
    "isUnlimited"
  ], 
  "bases": [
    "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo._VehicleRestoreInfo__getTimeGone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isLimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isUnlimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VehicleRestoreInfo(restoreType, changedAt, restoreDuration, restoreCooldown)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "changedAt", 
    "restoreCooldown", 
    "restoreDuration", 
    "restoreType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VehicleRestoreInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VehicleRestoreInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.changedAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.recycle_bin_requester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.recycle_bin_requester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRecycleBinRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.RecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreDuration (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._make (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._replace (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreCooldown (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.changedAt (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo.restoreType (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.IRecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **INHERITS** -> gui.shared.utils.requesters.recycle_bin_requester._VehicleRestoreInfo (Runtime class __bases__)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isUnlimited (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isRestorePossible (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.getRestoreCooldownTimeLeft (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isLimited (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo.isInCooldown (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo - **DECLARES_METHOD** -> gui.shared.utils.requesters.recycle_bin_requester.VehicleRestoreInfo._VehicleRestoreInfo__getTimeGone (Runtime class dictionary)
- gui.shared.utils.requesters.recycle_bin_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)