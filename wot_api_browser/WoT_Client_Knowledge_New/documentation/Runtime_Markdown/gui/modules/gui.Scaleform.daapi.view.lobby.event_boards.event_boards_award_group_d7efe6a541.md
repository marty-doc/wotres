# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group
- **Objects:** 10
- **Updated:** 2026-12-02 11:01:18

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_award_group.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AwardGroupsMeta", 
    "Event", 
    "EventBoardsAwardGroup", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setDataS", 
    "as_setEnabledS", 
    "as_setSelectedS", 
    "as_setTooltipsS", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setSelectedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setTooltipsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltips)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.showGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setActiveRewardGroup", 
    "showGroup"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.setActiveRewardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.showGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup - **INHERITS** -> gui.Scaleform.daapi.view.meta.AwardGroupsMeta.AwardGroupsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.setActiveRewardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.EventBoardsAwardGroup.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setSelectedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setTooltipsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.showGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group.AwardGroupsMeta.as_setEnabledS (Runtime class dictionary)