# gui.shared.utils.requesters.game_restrictions_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.game_restrictions_requester
- **Objects:** 20
- **Updated:** 2026-12-02 11:17:31

## Objects

### gui.shared.utils.requesters.game_restrictions_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/game_restrictions_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GameRestrictionsRequester", 
    "IGameRestrictionsRequester", 
    "RESTRICTION_KEY", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_requestCache", 
    "getKickAt", 
    "hasSessionLimit", 
    "privateChat", 
    "session", 
    "settings"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.getKickAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.hasSessionLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.privateChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.session

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getKickAt", 
    "hasSessionLimit", 
    "privateChat", 
    "session", 
    "settings"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.getKickAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.hasSessionLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.privateChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.session

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.game_restrictions_requester.RESTRICTION_KEY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PAYMENT", 
    "PRIVATE_CHAT", 
    "PUBLIC_CHAT", 
    "SESSION", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.game_restrictions_requester.RESTRICTION_KEY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.getKickAt (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.game_restrictions_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.getKickAt (Runtime class dictionary)