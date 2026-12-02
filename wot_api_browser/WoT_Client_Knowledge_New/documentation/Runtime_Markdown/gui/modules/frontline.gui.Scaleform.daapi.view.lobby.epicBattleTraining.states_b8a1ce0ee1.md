# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states
- **Objects:** 22
- **Updated:** 2026-12-02 10:59:05

## Objects

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EpicTrainingListState", 
    "EpicTrainingRoomState", 
    "LobbyStateDescription", 
    "PREBATTLE_ALIASES", 
    "R", 
    "SFViewLobbyState", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "absolute_import", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingListState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.EpicTrainingRoomState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.LobbyStateDescription.Info (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)