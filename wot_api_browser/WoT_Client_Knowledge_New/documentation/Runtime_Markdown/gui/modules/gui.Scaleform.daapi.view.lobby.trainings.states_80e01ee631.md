# gui.Scaleform.daapi.view.lobby.trainings.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.states
- **Objects:** 62
- **Updated:** 2026-12-02 11:02:19

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LobbyStateDescription", 
    "PREBATTLE_ALIASES", 
    "R", 
    "SFViewLobbyState", 
    "SetPlayerStateCtx", 
    "SubScopeSubLayerState", 
    "TrainingEntity", 
    "TrainingListState", 
    "TrainingRoomState", 
    "ViewKey", 
    "absolute_import", 
    "backport", 
    "prbEntityProperty", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription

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

### gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.states.R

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

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState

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

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState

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

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__enterTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateTrainingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__validateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._validateStatusIfModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeUserObserverStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState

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

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "prbEntity"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState"
}

### gui.Scaleform.daapi.view.lobby.trainings.states.ViewKey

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

### gui.Scaleform.daapi.view.lobby.trainings.states.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.states.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingListState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingRoomState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.showGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.assign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.TrainingEntity.getRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.states.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)