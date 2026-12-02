# gui.game_loading.state_machine.states.init_client.transitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.init_client.transitions
- **Objects:** 14
- **Updated:** 2026-12-02 11:05:46

## Objects

### gui.game_loading.state_machine.states.init_client.transitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/init_client/transitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientLoadingTransition", 
    "GameLoadingStatesEvents", 
    "LogosShownToClientLoadingStubTransition", 
    "LogosShownToClientLoadingTransition", 
    "SourceToSingleTargetTransition", 
    "StringEventTransition", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.ClientLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_apply", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._condition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, machine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition._condition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, machine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_apply", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.StringEventTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.SourceToSingleTargetTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.ClientLoadingTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.GameLoadingStatesEvents._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition._condition (Runtime class dictionary)