# gui.shared.utils.requesters.badges_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.badges_requester
- **Objects:** 14
- **Updated:** 2026-12-02 11:17:30

## Objects

### gui.shared.utils.requesters.badges_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/badges_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BadgesRequester", 
    "BigWorld", 
    "IBadgesRequester", 
    "absolute_import", 
    "getAvailableBadges", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.BadgesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_requestCache", 
    "available", 
    "selected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBadgesRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.BadgesRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.BadgesRequester.available

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.BadgesRequester.selected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.IBadgesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "available", 
    "selected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.IBadgesRequester.available

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.IBadgesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.IBadgesRequester.selected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.IBadgesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.badges_requester.getAvailableBadges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.badges_requester.BadgesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.BadgesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBadgesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.BadgesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.badges_requester.BadgesRequester.available (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.BadgesRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.badges_requester.BadgesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.BadgesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.badges_requester.BadgesRequester.selected (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.badges_requester.IBadgesRequester.available (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.badges_requester.IBadgesRequester.selected (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.badges_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)