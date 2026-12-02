# gui.gift_system.hubs.dev.hub_core

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.dev.hub_core
- **Objects:** 57
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.dev.hub_core

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/dev/hub_core.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftEventBaseHub", 
    "GiftEventDevGifter", 
    "GiftEventDevHub", 
    "GiftEventDevKeeper", 
    "GiftEventDevMessenger", 
    "GiftEventDevStamper", 
    "IDevMessagesPusher", 
    "_logger", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub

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

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isHistoryEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isWebStateEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onGifterResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onKeeperCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onStamperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateRequired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "sendGift"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.gifter.GiftEventBaseGifter", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter.sendGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_createGifter", 
    "_createKeeper", 
    "_createMessenger", 
    "_createStamper", 
    "_onGifterResponse", 
    "_onKeeperCleared", 
    "_onStamperUpdate", 
    "_updateSettings", 
    "destroy", 
    "reset"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.hub_core.GiftEventBaseHub", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSetting, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onGifterResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onKeeperCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onStamperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatMessage", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_formatMessage", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.hub_core.GiftEventDevStamper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_STAMPS"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.hub_core._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

## Relationships

- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **INHERITS** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter - **INHERITS** -> gui.gift_system.hubs.base.gifter.GiftEventBaseGifter (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevGifter.sendGift (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **INHERITS** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevKeeper._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **INHERITS** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **INHERITS** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.hub_core.GiftEventDevMessenger._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.hub_core - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.dev.hub_core.GiftEventDevStamper - **INHERITS** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper (Runtime class __bases__)