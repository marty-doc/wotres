# gui.lobby_state_machine.routable_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_state_machine.routable_view
- **Objects:** 3
- **Updated:** 2026-12-02 11:14:26

## Objects

### gui.lobby_state_machine.routable_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/routable_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IRoutableView", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.routable_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.routable_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.routable_view.IRoutableView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- gui.lobby_state_machine.routable_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.routable_view.IRoutableView - **DECLARES_METHOD** -> gui.lobby_state_machine.routable_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.lobby_state_machine.routable_view - **IMPORTS** -> typing (Runtime module namespace reference)