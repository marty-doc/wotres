# messenger.gui.Scaleform.channels.layout

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.layout
- **Objects:** 82
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.channels.layout

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/layout.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleLayout", 
    "BattleReplay", 
    "FILL_COLORS", 
    "IBattleChannelView", 
    "IChannelController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LobbyLayout", 
    "LobbyMessageBuilder", 
    "MembersDataProvider", 
    "SystemMessages", 
    "absolute_import", 
    "g_settings", 
    "isBattleChatEnabled"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "_formatMessage", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "getChannel", 
    "getHistory", 
    "getSettings", 
    "isEnabled", 
    "removeView", 
    "sendMessage", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout._formatMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.BattleLayout.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.BattleLayout.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.BattleLayout"
}

### messenger.gui.Scaleform.channels.layout.FILL_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IBattleChannelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addController", 
    "addMessage", 
    "removeController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IBattleChannelView.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IBattleChannelView"
}

### messenger.gui.Scaleform.channels.layout.IChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "activate", 
    "addCommand", 
    "addMessage", 
    "canSendMessage", 
    "deactivate", 
    "exit", 
    "getChannel", 
    "getHistory", 
    "hasUnreadMessages", 
    "hasUntrustedMembers", 
    "isEnabled", 
    "isJoined", 
    "join", 
    "removeMembersDP", 
    "sendCommand", 
    "sendMessage", 
    "setHistory", 
    "setMembersDP"
  ], 
  "bases": [
    "messenger.gui.interfaces.IEntityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.hasUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.hasUntrustedMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.removeMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.IChannelController.setMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.IChannelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._onModuleDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._refreshMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.getMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Localization and Text, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.removeMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyLayout.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Localization and Text, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyLayout.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyLayout"
}

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.MembersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.MembersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.layout.MembersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.channels.layout.isBattleChatEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (common=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

## Relationships

- messenger.gui.Scaleform.channels.layout.MembersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.MembersDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.channels.layout.MembersDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.channels.layout.MembersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.MembersDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout._formatMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout._formatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.BattleLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.BattleLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IBattleChannelView.removeController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IBattleChannelView.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IBattleChannelView.addController (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.layout.IChannelController - **INHERITS** -> messenger.gui.interfaces.IEntityController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.join (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.IChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.IChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.layout.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.gui.Scaleform.channels.layout - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.layout.FILL_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)