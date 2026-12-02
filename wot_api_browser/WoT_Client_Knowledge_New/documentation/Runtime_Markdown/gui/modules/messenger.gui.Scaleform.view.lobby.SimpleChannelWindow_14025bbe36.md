# messenger.gui.Scaleform.view.lobby.SimpleChannelWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.SimpleChannelWindow
- **Objects:** 61
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/SimpleChannelWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ChannelWindowEvent", 
    "ChannelWindowMeta", 
    "EVENT_BUS_SCOPE", 
    "FocusEvent", 
    "LobbyEntry", 
    "MESSENGER_SCOPE", 
    "MESSENGER_VIEW_ALIAS", 
    "MessengerEntry", 
    "PROTO_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SimpleChannelWindow", 
    "TARGET_ID", 
    "absolute_import", 
    "backport", 
    "channelsCtrlProperty", 
    "events", 
    "g_windowsStoredData", 
    "proto_getter"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ON_WINDOW_MINIMIZE", 
    "ON_WINDOW_POPULATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setCloseEnabledS", 
    "as_setTitleS", 
    "showFAQWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setCloseEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.FocusEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_LobbyEntry__handleLazyChannelCtlDestroyed", 
    "_LobbyEntry__handleLazyChannelCtlInited", 
    "_LobbyEntry__handleLobbyChannelCtlDestroyed", 
    "_LobbyEntry__handleLobbyChannelCtlInited", 
    "_LobbyEntry__handlePrbChannelControllerInited", 
    "_LobbyEntry__handleRqActivateChannel", 
    "_LobbyEntry__handleRqDeactivateChannel", 
    "_LobbyEntry__handleRqExitFromChannel", 
    "_LobbyEntry__me_onChannelInfoUpdated", 
    "_LobbyEntry__me_onCommandReceived", 
    "_LobbyEntry__me_onConnectingToSecureChannel", 
    "_LobbyEntry__me_onErrorReceived", 
    "_LobbyEntry__me_onHistoryReceived", 
    "_LobbyEntry__me_onMessageReceived", 
    "_LobbyEntry__me_onPlayerEnterChannelByAction", 
    "_LobbyEntry__me_onUserActionReceived", 
    "_LobbyEntry__setView4Ctrl", 
    "addClientMessage", 
    "carouselHandler", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "init", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__setView4Ctrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.carouselHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.R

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SimpleChannelWindow__ce_onChannelInfoUpdated", 
    "_SimpleChannelWindow__ce_onConnectStateChanged", 
    "_SimpleChannelWindow__checkConnectStatus", 
    "_SimpleChannelWindow__setInitialGeometry", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "channelsCtrl", 
    "chat", 
    "getChannelID", 
    "getClientID", 
    "getProtoType", 
    "onFocusIn", 
    "onWindowClose", 
    "onWindowMinimize", 
    "proto", 
    "showFAQWindow"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.chat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getChannelID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.TARGET_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.channelsCtrlProperty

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

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.g_windowsStoredData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter"
}

## Relationships

- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **INHERITS** -> messenger.gui.Scaleform.meta.ChannelWindowMeta.ChannelWindowMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__setInitialGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__checkConnectStatus (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._SimpleChannelWindow__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.chat (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getChannelID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getClientID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.getProtoType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onWindowMinimize (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SimpleChannelWindow.onFocusIn (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.FocusEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setTitleS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.showFAQWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.ChannelWindowMeta.as_setCloseEnabledS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.carouselHandler (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__setView4Ctrl (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.channelsCtrlProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow.SFViewLoadParams.uiImpl (Runtime property descriptor)