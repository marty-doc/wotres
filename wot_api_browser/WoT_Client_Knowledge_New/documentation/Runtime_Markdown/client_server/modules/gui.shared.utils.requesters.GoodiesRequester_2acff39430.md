# gui.shared.utils.requesters.GoodiesRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.GoodiesRequester
- **Objects:** 25
- **Updated:** 2026-12-02 11:17:25

## Objects

### gui.shared.utils.requesters.GoodiesRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/GoodiesRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GoodieVariable", 
    "GoodiesRequester", 
    "IGoodiesRequester", 
    "_ClanReserveInfo", 
    "absolute_import", 
    "iteritems", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieVariable(state, finishTime, count, expirations)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expirations", 
    "finishTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieVariable object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieVariable object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.GoodiesRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.GoodiesRequester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

## Relationships

- gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo - **INHERITS** -> gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)