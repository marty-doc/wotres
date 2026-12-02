# messenger.gui.Scaleform.lobby_entry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.lobby_entry
- **Objects:** 97
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.lobby_entry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/lobby_entry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ChannelManagementEvent", 
    "ChannelsCarouselHandler", 
    "ChannelsStorage", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IGUIEntry", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LobbyEntry", 
    "MESSENGER_SCOPE", 
    "MessengerEvent", 
    "MessengerStorageDescriptor", 
    "SystemMessages", 
    "TARGET_ID", 
    "absolute_import", 
    "antispam_message", 
    "channels", 
    "defaultdict", 
    "dialogs", 
    "events_dispatcher", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_windowsStoredData", 
    "getUserActionReceivedMessage", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelManagementEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_ChannelsCarouselHandler__adjustAndAddChannel", 
    "_ChannelsCarouselHandler__closeChannel", 
    "_ChannelsCarouselHandler__closeExcept", 
    "_ChannelsCarouselHandler__closeNonSystemChannel", 
    "_ChannelsCarouselHandler__handleCloseButtonClick", 
    "_ChannelsCarouselHandler__handleOnWindowChangeFocus", 
    "_ChannelsCarouselHandler__handleOnWindowChangeOpenState", 
    "_ChannelsCarouselHandler__handleOpenButtonClick", 
    "_ChannelsCarouselHandler__handleRequestToAdd", 
    "_ChannelsCarouselHandler__handleRequestToAddPrebattle", 
    "_ChannelsCarouselHandler__handleRequestToChange", 
    "_ChannelsCarouselHandler__handleRequestToRemove", 
    "_ChannelsCarouselHandler__handleRequestToRemovePreBattle", 
    "_ChannelsCarouselHandler__handleRequestToShow", 
    "_ChannelsCarouselHandler__handlerCloseAllExceptCurrent", 
    "_ChannelsCarouselHandler__handlerMinimizeAll", 
    "_ChannelsCarouselHandler__platoonCtrl", 
    "_ChannelsCarouselHandler__removeChannelFromList", 
    "_ChannelsCarouselHandler__setItemField", 
    "_ChannelsCarouselHandler__updateItemField", 
    "addChannel", 
    "app", 
    "channelsDP", 
    "clear", 
    "getManagerWindowGeometry", 
    "getWindowGeometry", 
    "handlers", 
    "init", 
    "notifyChannel", 
    "preBattleChannelsDP", 
    "removeChannel", 
    "removeChannels", 
    "setManagerWindowGeometry", 
    "setNextWindowGeometry", 
    "setWindowGeometry", 
    "start", 
    "stop", 
    "updateChannel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, targetList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, targetList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, wndType, key, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.addChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.channelsDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getManagerWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.handlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.notifyChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.preBattleChannelsDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setManagerWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setNextWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.updateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.IGUIEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.IGUIEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqActivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqDeactivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqExitFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__setView4Ctrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.carouselHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.LobbyEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.MESSENGER_SCOPE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.MessengerEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.lobby_entry.TARGET_ID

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.lobby_entry.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.lobby_entry.g_windowsStoredData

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

### messenger.gui.Scaleform.lobby_entry.getUserActionReceivedMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionIndex, user)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.lobby_entry.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.defaultdict - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.defaultdict.copy (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.antispam_message (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> messenger.gui.Scaleform.channels (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqActivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqDeactivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.carouselHandler (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleRqExitFromChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__setView4Ctrl (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry.ChannelManagementEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.app (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.preBattleChannelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.getManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.start (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.init (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.stop (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannels (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.updateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.handlers (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.clear (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.notifyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.setNextWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.lobby_entry.ChannelsCarouselHandler.channelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.lobby_entry.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.lobby_entry.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- messenger.gui.Scaleform.lobby_entry.MessengerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.lobby_entry - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- messenger.gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)