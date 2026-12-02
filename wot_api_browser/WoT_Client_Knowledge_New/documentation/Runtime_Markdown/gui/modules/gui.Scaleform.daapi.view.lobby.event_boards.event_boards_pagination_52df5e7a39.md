# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination
- **Objects:** 8
- **Updated:** 2026-12-02 11:01:20

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_pagination.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Event", 
    "EventBoardsPagination", 
    "PaginationMeta", 
    "absolute_import", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showPage", 
    "updatePage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.showPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.updatePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, page, pagesAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setEnabledS", 
    "as_setPageS", 
    "showPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftEnabled, rightEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setPageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.showPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setPageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.PaginationMeta.as_setEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination - **INHERITS** -> gui.Scaleform.daapi.view.meta.PaginationMeta.PaginationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.showPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination.EventBoardsPagination.updatePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination - **IMPORTS** -> Event (Runtime module namespace reference)