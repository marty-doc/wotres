# AvatarVehiclesInfoBase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarVehiclesInfoBase
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:43

## Objects

### AvatarVehiclesInfoBase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/AvatarVehiclesInfoBase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AvatarVehiclesInfoBase", 
    "BigWorld", 
    "VehInfoDiffBufferEntry", 
    "absolute_import", 
    "listitems", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "SET_VEH_INFO_FMT", 
    "_onVehicleUpdated", 
    "_updateVehicleInfo", 
    "avatar", 
    "setNested_vehiclesInfo", 
    "setSlice_vehiclesInfo", 
    "setVehInfo_fogOfWar", 
    "setVehInfo_frags", 
    "setVehInfo_isAlive", 
    "setVehInfo_isAvatarReady", 
    "setVehInfo_isTeamKiller", 
    "setVehInfo_position", 
    "setVehInfo_tkills"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._onVehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diffBuffer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setNested_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setSlice_vehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_fogOfWar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_frags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_position

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_tkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.AvatarVehiclesInfoBase"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehInfoDiffBufferEntry(new, prev)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "new", 
    "prev"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehInfoDiffBufferEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehInfoDiffBufferEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.new

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.prev

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarVehiclesInfoBase.VehInfoDiffBufferEntry"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarVehiclesInfoBase.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._make (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._replace (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.VehInfoDiffBufferEntry._asdict (Runtime class dictionary)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **DECLARES_PROPERTY** -> AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.new (Runtime property descriptor)
- AvatarVehiclesInfoBase.VehInfoDiffBufferEntry - **DECLARES_PROPERTY** -> AvatarVehiclesInfoBase.VehInfoDiffBufferEntry.prev (Runtime property descriptor)
- AvatarVehiclesInfoBase - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setNested_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setSlice_vehiclesInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAvatarReady (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isTeamKiller (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._onVehicleUpdated (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_position (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_tkills (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_frags (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_fogOfWar (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_PROPERTY** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.avatar (Runtime property descriptor)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase._updateVehicleInfo (Runtime class dictionary)
- AvatarVehiclesInfoBase.AvatarVehiclesInfoBase - **DECLARES_METHOD** -> AvatarVehiclesInfoBase.AvatarVehiclesInfoBase.setVehInfo_isAlive (Runtime class dictionary)