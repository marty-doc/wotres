# messenger.gui.Scaleform.data.ChannelsCarouselHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.data.ChannelsCarouselHandler
- **Objects:** 123
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.data.ChannelsCarouselHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "ChannelFindCriteria", 
    "ChannelManagementEvent", 
    "ChannelsCarouselHandler", 
    "ChannelsDataProvider", 
    "ChatSessionController", 
    "EVENT_BUS_SCOPE", 
    "ExternalCriteria", 
    "IPlatoonController", 
    "LOG_ERROR", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PreBattleChannelEvent", 
    "WindowLayer", 
    "absolute_import", 
    "channel_num_gen", 
    "dependency", 
    "events_dispatcher", 
    "g_eventBus", 
    "sf_lobby", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ExternalCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelManagementEvent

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler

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

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, targetList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, targetList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, wndType, key, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.addChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.channelsDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getManagerWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.handlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.notifyChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.preBattleChannelsDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setManagerWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setNextWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setWindowGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.updateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addItem", 
    "buildList", 
    "clear", 
    "clearItemField", 
    "collection", 
    "refresh", 
    "removeItem", 
    "setItemField", 
    "setItemFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clearItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChatSessionController__gameSession", 
    "_ChatSessionController__onUserStatusUpdated", 
    "_addListeners", 
    "_removeListeners", 
    "_sendMsg", 
    "activate", 
    "exit", 
    "hasUntrustedMembers", 
    "isJoined", 
    "isMinorMessagesRestricted", 
    "notifyMinorChatRestriction", 
    "setHistory", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._ChatSessionController__onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._sendMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.hasUntrustedMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isMinorMessagesRestricted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.notifyMinorChatRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.PreBattleChannelEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "REQUEST_TO_ADD_PRE_BATTLE_CHANNEL", 
    "REQUEST_TO_REMOVE_PRE_BATTLE_CHANNEL"
  ], 
  "bases": [
    "gui.shared.events.ChannelManagementEvent"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, Hangar and Garage

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### messenger.gui.Scaleform.data.ChannelsCarouselHandler.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- messenger.gui.Scaleform.data.ChannelsCarouselHandler.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelManagementEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.app (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemove (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__adjustAndAddChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__removeChannelFromList (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.preBattleChannelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToRemovePreBattle (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOpenButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerCloseAllExceptCurrent (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleCloseButtonClick (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.getManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeNonSystemChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__updateItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.start (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeOpenState (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handlerMinimizeAll (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToChange (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToShow (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.stop (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannels (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAddPrebattle (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleRequestToAdd (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.updateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.handlers (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.notifyChannel (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setManagerWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__handleOnWindowChangeFocus (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler._ChannelsCarouselHandler__closeExcept (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.setNextWindowGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsCarouselHandler.channelsDP (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.addItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.clearItemField (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.refresh (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.removeItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelsDataProvider.setItemFields (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ExternalCriteria.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **INHERITS** -> messenger.gui.Scaleform.channels.xmpp.lobby_controllers._ChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._ChatSessionController__onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.activate (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController._sendMsg (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.notifyMinorChatRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.exit (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChatSessionController.isMinorMessagesRestricted (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.PreBattleChannelEvent - **INHERITS** -> gui.shared.events.ChannelManagementEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria - **INHERITS** -> gui.Scaleform.framework.managers.containers.ExternalCriteria (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.ChannelFindCriteria.find (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInCoolDown (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntity (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getSquadManStates (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.canStartSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.cancelSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.createPlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.destroyUI (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.leavePlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInQueue (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.startSearch (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getChannelController (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPopoverParams (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.setPopoverParams (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.isInPlatoon (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getPermissions (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getFunctionalState (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.ChannelsCarouselHandler.IPlatoonController.getQueueType (Runtime class dictionary)
- messenger.gui.Scaleform.data.ChannelsCarouselHandler.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)