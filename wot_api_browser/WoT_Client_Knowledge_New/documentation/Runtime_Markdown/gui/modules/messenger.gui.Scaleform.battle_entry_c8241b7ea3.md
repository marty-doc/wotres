# messenger.gui.Scaleform.battle_entry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.battle_entry
- **Objects:** 67
- **Updated:** 2026-12-02 11:21:47

## Objects

### messenger.gui.Scaleform.battle_entry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/battle_entry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "BattleEntry", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "ChannelManagementEvent", 
    "ChannelsStorage", 
    "EVENT_BUS_SCOPE", 
    "FILL_COLORS", 
    "IGUIEntry", 
    "Keys", 
    "LOG_ERROR", 
    "MESSENGER_COMMAND_TYPE", 
    "MESSENGER_SCOPE", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "absolute_import", 
    "channels", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_settings", 
    "getMessageFormatter", 
    "getUserActionReceivedMessage", 
    "proto_getter", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_BattleEntry__handleCTRLPressed", 
    "_BattleEntry__handleChannelControllerInited", 
    "_BattleEntry__handleEnterPressed", 
    "_BattleEntry__handleRegisterBattleView", 
    "_BattleEntry__handleUnregisterBattleView", 
    "_BattleEntry__me_onBattleUserActionReceived", 
    "_BattleEntry__me_onCommandReceived", 
    "_BattleEntry__me_onCustomMessage", 
    "_BattleEntry__me_onErrorReceived", 
    "_BattleEntry__me_onHistoryReceived", 
    "_BattleEntry__me_onMessageReceived", 
    "_BattleEntry__ms_onColorsSchemesUpdated", 
    "_BattleEntry__ms_onUserPreferencesUpdated", 
    "_BattleEntry__setEnable", 
    "_BattleEntry__setFocused", 
    "_BattleEntry__setNextReceiver", 
    "_BattleEntry__showCustomMessage", 
    "_BattleEntry__showErrorMessage", 
    "addClientMessage", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "enable", 
    "handleKey", 
    "init", 
    "isFocused", 
    "proto", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleCTRLPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLeftCtrl, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleEnterPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleRegisterBattleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleUnregisterBattleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onBattleUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCustomMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onColorsSchemesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setNextReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showCustomMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showErrorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.BattleEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelManagementEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MESSAGE_FADING_ENABLED", 
    "REGISTER_BATTLE", 
    "REQUEST_TO_ACTIVATE", 
    "REQUEST_TO_ADD", 
    "REQUEST_TO_CHANGE", 
    "REQUEST_TO_DEACTIVATE", 
    "REQUEST_TO_EXIT", 
    "REQUEST_TO_REMOVE", 
    "REQUEST_TO_SHOW", 
    "UNREGISTER_BATTLE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.ChannelsStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.FILL_COLORS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.IGUIEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.IGUIEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.MESSENGER_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.MessengerEvent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.PROTO_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.getMessageFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionMessage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.getUserActionReceivedMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionIndex, user)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.proto_getter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.battle_entry.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.battle_entry.proto_getter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.battle_entry.IGUIEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleUnregisterBattleView (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.enable (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setEnable (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.battle_entry.BattleEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__ms_onColorsSchemesUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleEnterPressed (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleCTRLPressed (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showCustomMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__setNextReceiver (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onBattleUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__handleRegisterBattleView (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onCustomMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__showErrorMessage (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BattleEntry._BattleEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry - **IMPORTS** -> messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry.ChannelManagementEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry - **IMPORTS** -> Keys (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.gui.Scaleform.battle_entry.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.MessengerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.battle_entry.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.battle_entry.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.battle_entry.FILL_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)