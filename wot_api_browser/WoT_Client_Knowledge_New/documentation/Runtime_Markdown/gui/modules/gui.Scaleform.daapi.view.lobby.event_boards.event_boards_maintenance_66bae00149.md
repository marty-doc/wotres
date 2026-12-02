# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance
- **Objects:** 5
- **Updated:** 2026-12-02 11:01:20

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_maintenance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "EventBoardsMaintenance", 
    "MaintenanceComponentMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance - **INHERITS** -> gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta.refresh (Runtime class dictionary)