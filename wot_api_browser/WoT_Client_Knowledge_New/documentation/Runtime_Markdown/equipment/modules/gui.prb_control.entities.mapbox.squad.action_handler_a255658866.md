# gui.prb_control.entities.mapbox.squad.action_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.mapbox.squad.action_handler
- **Objects:** 5
- **Updated:** 2026-12-02 11:15:26

## Objects

### gui.prb_control.entities.mapbox.squad.action_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/mapbox/squad/action_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BalancedSquadActionsHandler", 
    "MapboxSquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isSquadHavePlayersInBattle", 
    "_validateUnitState"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.prb_control.entities.mapbox.squad.action_handler.MapboxSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.action_handler.MapboxSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler (Runtime class __bases__)