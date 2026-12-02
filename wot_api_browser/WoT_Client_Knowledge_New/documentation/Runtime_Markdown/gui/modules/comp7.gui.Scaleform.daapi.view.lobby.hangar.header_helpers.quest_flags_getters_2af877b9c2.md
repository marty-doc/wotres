# comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:01

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseQuestFlagsGetter", 
    "Comp7QuestFlagsGetter", 
    "Comp7TournamentQuestFlagsGetter", 
    "QuestFlagTypes", 
    "absolute_import"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter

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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7QuestFlagsGetter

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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7TournamentQuestFlagsGetter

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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes"
  ]
}

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7TournamentQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.QuestFlagTypes - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.Comp7QuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)