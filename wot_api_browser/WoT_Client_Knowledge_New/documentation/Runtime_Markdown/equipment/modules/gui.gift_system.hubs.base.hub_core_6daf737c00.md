# gui.gift_system.hubs.base.hub_core

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.base.hub_core
- **Objects:** 102
- **Updated:** 2026-12-02 11:05:48

## Objects

### gui.gift_system.hubs.base.hub_core

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/base/hub_core.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "GiftEventBaseGifter", 
    "GiftEventBaseHub", 
    "GiftEventBaseKeeper", 
    "GiftEventBaseMessenger", 
    "GiftEventBaseStamper", 
    "HubUpdateReason", 
    "IGiftEventHub", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GiftEventBaseGifter__doExternalRequest", 
    "_GiftEventBaseGifter__requestCtx", 
    "_GiftEventBaseGifter__responseCallback", 
    "_GiftEventBaseGifter__webController", 
    "_isRequestsEnabled", 
    "destroy", 
    "getActiveRequest", 
    "getRequestRestriction", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.IGiftEventGifter"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._isRequestsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getActiveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getRequestRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_createGifter", 
    "_createKeeper", 
    "_createMessenger", 
    "_createStamper", 
    "_eventManager", 
    "_gifter", 
    "_isHistoryEnabled", 
    "_isHistoryReceived", 
    "_isWebStateEnabled", 
    "_isWebStateReceived", 
    "_keeper", 
    "_messenger", 
    "_onGifterResponse", 
    "_onKeeperCleared", 
    "_onStamperUpdate", 
    "_settings", 
    "_stamper", 
    "_updateSettings", 
    "destroy", 
    "getGifter", 
    "getKeeper", 
    "getMessenger", 
    "getSettings", 
    "getStamper", 
    "isHistoryReceived", 
    "isHistoryRequired", 
    "isWebStateReceived", 
    "isWebStateRequired", 
    "onHubUpdated", 
    "processHistory", 
    "processMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isHistoryEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isWebStateEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onGifterResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onKeeperCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onStamperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateRequired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_GiftEventBaseKeeper__clearAllRelations", 
    "_GiftEventBaseKeeper__clearCallback", 
    "_GiftEventBaseKeeper__currentTimeInterval", 
    "_GiftEventBaseKeeper__expireDelta", 
    "_GiftEventBaseKeeper__expireTime", 
    "_GiftEventBaseKeeper__getTimestampInterval", 
    "_GiftEventBaseKeeper__incomeRelations", 
    "_GiftEventBaseKeeper__isCurrentTimestamp", 
    "_GiftEventBaseKeeper__outcomeRelations", 
    "_GiftEventBaseKeeper__sendLimit", 
    "_GiftEventBaseKeeper__updateCurrentTimeInterval", 
    "_GiftEventBaseKeeper__updateExpiredRelations", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "destroy", 
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getClearingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getExpirationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getIncomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getOutcomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getSendLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftEventBaseMessenger__isMessagesAllowed", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.setMessagesAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_GiftEventBaseStamper__initBalanceWatchers", 
    "_GiftEventBaseStamper__isBalanceAvailable", 
    "_GiftEventBaseStamper__itemsCache", 
    "_GiftEventBaseStamper__notifyGiftEventHub", 
    "_GiftEventBaseStamper__onItemsSyncCompleted", 
    "_GiftEventBaseStamper__updateBalanceAvailability", 
    "_GiftEventBaseStamper__updateBalanceContent", 
    "_GiftEventBaseStamper__updateCallback", 
    "_GiftEventBaseStamper__wasBalanceAvailable", 
    "_STAMPS", 
    "_isNotificationsEnabled", 
    "destroy", 
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._isNotificationsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.getStampCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stampName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.isBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.wasBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.HubUpdateReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "HISTORY", 
    "INCOME_GIFT", 
    "KEEPER_CLEAR", 
    "OUTCOME_GIFT", 
    "SETTINGS", 
    "STAMPER_UPDATE", 
    "WEB_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.HubUpdateReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.HubUpdateReason"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "destroy", 
    "getGifter", 
    "getKeeper", 
    "getMessenger", 
    "getSettings", 
    "getStamper", 
    "isHistoryReceived", 
    "isHistoryRequired", 
    "isWebStateReceived", 
    "isWebStateRequired", 
    "onHubUpdated", 
    "processHistory", 
    "processMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.getStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateRequired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.hub_core.IGiftEventHub.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.hub_core.IGiftEventHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

## Relationships

- gui.gift_system.hubs.base.hub_core.HubUpdateReason - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.HubUpdateReason - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.HubUpdateReason._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **INHERITS** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **INHERITS** -> gui.gift_system.hubs.base.gifter.IGiftEventGifter (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._isRequestsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter._GiftEventBaseGifter__doExternalRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getActiveRequest (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseGifter.getRequestRestriction (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **INHERITS** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.EventManager - **DECLARES_PROPERTY** -> gui.gift_system.hubs.base.hub_core.EventManager.hasAnyListener (Runtime property descriptor)
- gui.gift_system.hubs.base.hub_core.EventManager - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.EventManager.clear (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.EventManager - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.EventManager.register (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **INHERITS** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.IGiftEventHub - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **INHERITS** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.hub_core.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.gift_system.hubs.base.hub_core.Event - **DECLARES_METHOD** -> gui.gift_system.hubs.base.hub_core.Event.clear (Runtime class dictionary)