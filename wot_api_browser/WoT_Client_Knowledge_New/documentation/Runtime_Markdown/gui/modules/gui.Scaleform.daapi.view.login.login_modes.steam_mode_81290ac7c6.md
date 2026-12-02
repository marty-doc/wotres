# gui.Scaleform.daapi.view.login.login_modes.steam_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.login_modes.steam_mode
- **Objects:** 32
- **Updated:** 2026-12-02 11:02:41

## Objects

### gui.Scaleform.daapi.view.login.login_modes.steam_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/login_modes/steam_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseWgcMode", 
    "DialogsInterface", 
    "IGameplayLogic", 
    "SteamMode", 
    "WGC", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onWgcError", 
    "destroy", 
    "doLogin", 
    "login", 
    "onPopulate", 
    "showRememberServerWarning", 
    "skipRejectionError", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode._onWgcError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, password, serverName, isSocialToken2Login)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.showRememberServerWarning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.skipRejectionError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SteamMode__checkWgcAvailable", 
    "_SteamMode__gameplay", 
    "_SteamMode__onDialogCallback", 
    "_onWgcError", 
    "onPopulate", 
    "updateForm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode"
  ]
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__checkWgcAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__onDialogCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._onWgcError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

### gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.updateForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode"
}

## Relationships

- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_wgc_mode.BaseWgcMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__checkWgcAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._SteamMode__onDialogCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.SteamMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode - **IMPORTS** -> WGC (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **INHERITS** -> gui.Scaleform.daapi.view.login.login_modes.base_mode.BaseMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.showRememberServerWarning (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.updateForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode._onWgcError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.login (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.doLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.skipRejectionError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.BaseWgcMode.onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.login_modes.steam_mode.IGameplayLogic.addStateObserver (Runtime class dictionary)