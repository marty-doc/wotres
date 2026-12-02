# gui.lobby_state_machine.resource_mapping

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_state_machine.resource_mapping
- **Objects:** 28
- **Updated:** 2026-12-02 11:14:26

## Objects

### gui.lobby_state_machine.resource_mapping

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/resource_mapping.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "LobbyState", 
    "_RESOURCE_LAYOUT_TO_STATE_ID_MAPPING", 
    "_STATE_ID_TO_RESOURCE_ID_MAPPING", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "logging", 
    "mappedToResourceId", 
    "resIdToStateId", 
    "resLayoutToStateId", 
    "stateIdToResId", 
    "stateIdToResLayout", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.resource_mapping.LobbyState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.mappedToResourceId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceAccessor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.resIdToStateId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.resLayoutToStateId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.stateIdToResId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.lobby_state_machine.resource_mapping.stateIdToResLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.lobby_state_machine.resource_mapping - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lobby_state_machine.resource_mapping - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.resource_mapping - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lobby_state_machine.resource_mapping.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.resource_mapping.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.resource_mapping - **IMPORTS** -> typing (Runtime module namespace reference)