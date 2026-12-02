# gui.challenges.challenges_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.challenges.challenges_requester
- **Objects:** 13
- **Updated:** 2026-12-02 11:04:45

## Objects

### gui.challenges.challenges_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/challenges/challenges_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "CHALLENGES_PDATA_KEY", 
    "ChallengesRequester", 
    "IChallengesRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.AbstractSyncDataRequester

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

### gui.challenges.challenges_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.CHALLENGES_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

challenges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.ChallengesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getUsedFreeRestarts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IChallengesRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.ChallengesRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.challenges.challenges_requester.ChallengesRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.ChallengesRequester.getUsedFreeRestarts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.IChallengesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getUsedFreeRestarts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.challenges.challenges_requester.IChallengesRequester.getUsedFreeRestarts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_requester.IChallengesRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.challenges.challenges_requester.IChallengesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.IChallengesRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.IChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.ChallengesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IChallengesRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.ChallengesRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.ChallengesRequester._requestCache (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.ChallengesRequester._preprocessValidData (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.ChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.challenges.challenges_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.challenges.challenges_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)