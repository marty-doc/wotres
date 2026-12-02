# gui.impl.lobby.dialogs.quit_game_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.quit_game_dialog
- **Objects:** 57
- **Updated:** 2026-12-02 11:11:49

## Objects

### gui.impl.lobby.dialogs.quit_game_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/quit_game_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BattleGUIKeyHandler", 
    "DialogButtons", 
    "DialogPresets", 
    "DialogWindow", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "IAppLoader", 
    "QuitGameDialogWindow", 
    "R", 
    "_RESIZE_TRIGER_WIDTH", 
    "_logger", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.quit_game_dialog.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._removeAllButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.bottomContentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuitGameDialogWindow__appLoader", 
    "_QuitGameDialogWindow__onResize", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "handleEscKey"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._QuitGameDialogWindow__onResize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._battleApp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow"
}

### gui.impl.lobby.dialogs.quit_game_dialog.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.quit_game_dialog._RESIZE_TRIGER_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1450

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.quit_game_dialog._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.impl.lobby.dialogs.quit_game_dialog - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **INHERITS** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow.handleEscKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._battleApp (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.QuitGameDialogWindow._QuitGameDialogWindow__onResize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.quit_game_dialog.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.quit_game_dialog.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.quit_game_dialog - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.impl.lobby.dialogs.quit_game_dialog.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)