# messenger.gui.Scaleform.channels.bw.lobby_controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw.lobby_controllers
- **Objects:** 108
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.channels.bw.lobby_controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw/lobby_controllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AutoInviteEvent", 
    "AutoInviteTextFormatter", 
    "BSLazyChannelController", 
    "BigWorld", 
    "CHAT_MEMBER_GROUP", 
    "EVENT_BUS_SCOPE", 
    "LOG_DEBUG", 
    "LazyChannelController", 
    "LobbyChannelController", 
    "LobbyLayout", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "UsersStorage", 
    "_ChannelController", 
    "absolute_import", 
    "constants", 
    "cooldown", 
    "events_dispatcher", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_prbLoader", 
    "g_settings", 
    "isCurrentPlayer", 
    "proto_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "INVITE_RECEIVED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getNote", 
    "getText", 
    "prbAutoInvites", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbAutoInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "NOTIFICATION_ICON", 
    "NOTIFICATION_ICON_DEFAULT", 
    "_BSLazyChannelController__addNotification", 
    "_BSLazyChannelController__handleAutoInviteReceived", 
    "_addListeners", 
    "_removeListeners", 
    "clear", 
    "getHistory"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__addNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__handleAutoInviteReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LazyChannelController__EXIT_DELAY", 
    "_LazyChannelController__clearExitCallback", 
    "_LazyChannelController__exitFromLazyChannel", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "activate", 
    "addMessage", 
    "deactivate", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__clearExitCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__exitFromLazyChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController"
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyChannelController__me_onUserActionReceived", 
    "_LobbyChannelController__me_onUsersReceived", 
    "_addListeners", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_onConnectStateChanged", 
    "_removeListeners"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_addListeners", 
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_onModuleDispose", 
    "_refreshMembersDP", 
    "_removeListeners", 
    "activate", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "deactivate", 
    "fireDestroyEvent", 
    "fireInitEvent", 
    "getChannel", 
    "getHistory", 
    "getMemInputText", 
    "isJoined", 
    "removeMembersDP", 
    "removeView", 
    "sendMessage", 
    "setHistory", 
    "setMemInputText", 
    "setMembersDP", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._onModuleDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._refreshMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Localization and Text

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout"
}

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.PROTO_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_addListeners", 
    "_broadcast", 
    "_format", 
    "_onConnectStateChanged", 
    "_onMembersListChanged", 
    "_removeListeners", 
    "canSendMessage", 
    "exit", 
    "join", 
    "proto", 
    "proto_v2", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.LobbyLayout"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__handleAutoInviteReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._BSLazyChannelController__addNotification (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.BSLazyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.layout.LobbyLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LobbyChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers - **IMPORTS** -> messenger.proto.bw.cooldown (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__exitFromLazyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.LazyChannelController._LazyChannelController__clearExitCallback (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers - **IMPORTS** -> constants (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbDispatcher (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.prbAutoInvites (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteTextFormatter.getNote (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.MessengerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw.lobby_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw.lobby_controllers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw.lobby_controllers.AutoInviteEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)