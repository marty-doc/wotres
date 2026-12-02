# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay
- **Objects:** 10
- **Updated:** 2026-12-02 11:01:19

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_battle_overlay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EventBoardsBattleOverlay", 
    "EventBoardsBattleOverlayMeta", 
    "absolute_import", 
    "getSummaryInfoData"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventBoardsBattleOverlay__opener", 
    "setOpener"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventBoardsBattleOverlayMeta.EventBoardsBattleOverlayMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay.setOpener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setDataS", 
    "as_setExperienceDataS", 
    "as_setStatisticsDataS", 
    "as_setTableDataS", 
    "as_setTableHeaderDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setExperienceDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setStatisticsDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setTableDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setTableHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.getSummaryInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, leaderboard, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setExperienceDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setStatisticsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setTableDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlayMeta.as_setTableHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay - **INHERITS** -> gui.Scaleform.daapi.view.meta.EventBoardsBattleOverlayMeta.EventBoardsBattleOverlayMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay.EventBoardsBattleOverlay.setOpener (Runtime class dictionary)