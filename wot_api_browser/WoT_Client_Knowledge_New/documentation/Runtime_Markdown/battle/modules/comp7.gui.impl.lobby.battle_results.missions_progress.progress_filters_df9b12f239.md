# comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters
- **Objects:** 20
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Comp7QuestType", 
    "Comp7VehicleProgressHelper", 
    "IComp7WeeklyQuestsController", 
    "_getComp7StyleProgressionQuestIDs", 
    "absolute_import", 
    "commonBattleQuestsProgressFilter", 
    "comp7CommonBattleQuestsProgressFilter", 
    "comp7CustomizationQuestsProgressFilter", 
    "comp7VehicleProgressFilter", 
    "comp7WeeklyQuestsProgressFilter", 
    "dependency", 
    "findFirst", 
    "getComp7ProgressionStyle", 
    "getComp7QuestType", 
    "isComp7Quest", 
    "isQuestCompleted", 
    "packQuestProgressData", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVITY", 
    "PERIODIC", 
    "RANKS", 
    "TOKENS", 
    "WEEKLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isVisible"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7VehicleProgressHelper__comp7Ctrl", 
    "_getAvgVehicleXp"
  ], 
  "bases": [
    "gui.battle_results.progress.research.VehicleProgressHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters._getComp7StyleProgressionQuestIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.commonBattleQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CommonBattleQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7CustomizationQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7VehicleProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.comp7WeeklyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7ProgressionStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.getComp7QuestType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isComp7Quest

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.packQuestProgressData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID, allCommonQuests, qProgress, isCompleted)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper - **INHERITS** -> gui.battle_results.progress.research.VehicleProgressHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_filters.Comp7QuestType.isVisible (Runtime class dictionary)