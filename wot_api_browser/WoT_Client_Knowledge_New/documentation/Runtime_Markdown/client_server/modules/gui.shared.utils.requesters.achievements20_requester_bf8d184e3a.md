# gui.shared.utils.requesters.achievements20_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.achievements20_requester
- **Objects:** 20
- **Updated:** 2026-12-02 11:17:30

## Objects

### gui.shared.utils.requesters.achievements20_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/achievements20_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "Achievements20Requester", 
    "AchievementsLayoutStates", 
    "BigWorld", 
    "IAchievements20Requester", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getAchievementBitmask", 
    "getLayout", 
    "getLayoutLength", 
    "getLayoutState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAchievements20Requester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getAchievementBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.Achievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAchievementBitmask", 
    "getLayout", 
    "getLayoutLength", 
    "getLayoutState"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getAchievementBitmask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.AchievementsLayoutStates._member_type_ (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.IAchievements20Requester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IAchievements20Requester (Runtime class __bases__)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.utils.requesters.achievements20_requester.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.utils.requesters.achievements20_requester.Achievements20Requester.getLayout (Runtime class dictionary)