# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters
- **Objects:** 15
- **Updated:** 2026-12-02 11:01:31

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseQuestFlagsGetter", 
    "DefaultQuestFlagsGetter", 
    "IQuestFlagsGetter", 
    "MapboxQuestFlagsGetter", 
    "QuestFlagTypes", 
    "RankedQuestFlagsGetter", 
    "absolute_import", 
    "collectQuestFlags", 
    "findFirst", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALL_QUEST_FLAGS", 
    "_BaseQuestFlagsGetter__getAllQuestFlags", 
    "_SUPPORTED_FLAGS", 
    "_isQuestFlagsVisible", 
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.DefaultQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.MapboxQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ROYALE", 
    "ELEN", 
    "EPIC", 
    "MAPBOX", 
    "MARATHON", 
    "PERSONAL_MISSIONS", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.RankedQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.collectQuestFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.DefaultQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.MapboxQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.RankedQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)