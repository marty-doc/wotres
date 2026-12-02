# gui.lobby_ctx_listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_ctx_listener
- **Objects:** 5
- **Updated:** 2026-12-02 11:14:25

## Objects

### gui.lobby_ctx_listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_ctx_listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LobbyContextChangeListener", 
    "_CHANGE_NOTIFIERS", 
    "_getValueFromPath", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_ctx_listener.LobbyContextChangeListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyContextChangeListener__notifiers", 
    "_LobbyContextChangeListener__proxy", 
    "addNotifier", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_ctx_listener.LobbyContextChangeListener.addNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_ctx_listener.LobbyContextChangeListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_ctx_listener.LobbyContextChangeListener.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_ctx_listener.LobbyContextChangeListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_ctx_listener._getValueFromPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

## Relationships

- gui.lobby_ctx_listener.LobbyContextChangeListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_ctx_listener.LobbyContextChangeListener - **DECLARES_METHOD** -> gui.lobby_ctx_listener.LobbyContextChangeListener.addNotifier (Runtime class dictionary)
- gui.lobby_ctx_listener.LobbyContextChangeListener - **DECLARES_METHOD** -> gui.lobby_ctx_listener.LobbyContextChangeListener.update (Runtime class dictionary)