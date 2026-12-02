# gui.shared.utils.requesters.gift_system_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.gift_system_requester
- **Objects:** 11
- **Updated:** 2026-12-02 11:17:31

## Objects

### gui.shared.utils.requesters.gift_system_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/gift_system_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GiftSystemRequester", 
    "IGiftSystemRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_requestCache", 
    "isHistoryReady"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGiftSystemRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester.isHistoryReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isHistoryReady"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester.isHistoryReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.gift_system_requester.IGiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGiftSystemRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.gift_system_requester.GiftSystemRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.gift_system_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.gift_system_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)