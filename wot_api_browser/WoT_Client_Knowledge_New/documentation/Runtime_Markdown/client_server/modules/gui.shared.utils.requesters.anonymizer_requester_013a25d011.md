# gui.shared.utils.requesters.anonymizer_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.anonymizer_requester
- **Objects:** 13
- **Updated:** 2026-12-02 11:17:30

## Objects

### gui.shared.utils.requesters.anonymizer_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/anonymizer_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "AnonymizerRequester", 
    "BigWorld", 
    "IAnonymizerRequester", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_requestCache", 
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAnonymizerRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.contactsFeedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.isPlayerAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.contactsFeedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.isPlayerAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IAnonymizerRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.anonymizer_requester.AnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.anonymizer_requester.IAnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.utils.requesters.anonymizer_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.anonymizer_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.anonymizer_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)