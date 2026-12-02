# fun_random.gui.Scaleform.daapi.view.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform.daapi.view.lobby.states
- **Objects:** 15
- **Updated:** 2026-12-02 10:59:20

## Objects

### fun_random.gui.Scaleform.daapi.view.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FUNRANDOM_ALIASES", 
    "FunRandomPrimeTimeState", 
    "SFViewLobbyState", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "absolute_import", 
    "registerStates", 
    "registerTransitions"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.FUNRANDOM_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState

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

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState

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

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState"
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.ViewKey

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

### fun_random.gui.Scaleform.daapi.view.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.FunRandomPrimeTimeState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.FUNRANDOM_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)