# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants
- **Objects:** 26
- **Updated:** 2026-12-02 11:01:29

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/flag_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleQuestsFlag", 
    "ElenQuestsFlag", 
    "MapboxQuestsFlag", 
    "MarathonQuestsFlag", 
    "PersonalMissionsFlag", 
    "QuestFlagTypes", 
    "RankedQuestsFlag", 
    "absolute_import", 
    "registerQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getLabelAndFlagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalCount, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ElenQuestsFlag__connectionMgr", 
    "_ElenQuestsFlag__eventsController", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxQuestsFlag__mapboxController", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MarathonQuestsFlag__marathonsCtrl", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PersonalMissionsFlag__eventsCache", 
    "_PersonalMissionsFlag__limitedUIController", 
    "_PersonalMissionsFlag__lobbyContext", 
    "_PersonalMissionsFlag__showAvailablePMOperation", 
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag._PersonalMissionsFlag__showAvailablePMOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes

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

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_RankedQuestsFlag__rankedController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.registerQuestFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questFlagType, flagCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag._PersonalMissionsFlag__showAvailablePMOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.PersonalMissionsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.BattleQuestsFlag._getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.ElenQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MapboxQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.MarathonQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.RankedQuestsFlag.showQuestsInfo (Runtime class dictionary)