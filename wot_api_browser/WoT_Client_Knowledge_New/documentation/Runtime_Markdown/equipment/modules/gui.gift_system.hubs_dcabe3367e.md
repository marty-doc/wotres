# gui.gift_system.hubs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs
- **Objects:** 40
- **Updated:** 2026-12-02 11:05:47

## Objects

### gui.gift_system.hubs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GiftEventBaseHub", 
    "GiftEventDevHub", 
    "GiftEventID", 
    "_HUB_BY_EVENT_ID", 
    "base", 
    "createGiftEventHub", 
    "dev", 
    "subsystems", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub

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

### gui.gift_system.hubs.GiftEventBaseHub._createGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._createKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._createMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.GiftEventBaseHub._createStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._isHistoryEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._isWebStateEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._onGifterResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._onKeeperCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._onStamperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.GiftEventBaseHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.getGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.getKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.getMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.GiftEventBaseHub.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.GiftEventBaseHub.getStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.isHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.isHistoryRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.isWebStateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.isWebStateRequired

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.processHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.GiftEventBaseHub.processMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.GiftEventBaseHub.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.GiftEventBaseHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventBaseHub.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventBaseHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.GiftEventDevHub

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

### gui.gift_system.hubs.GiftEventDevHub._createGifter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._createKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._createMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSetting, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.GiftEventDevHub._createStamper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._onGifterResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._onKeeperCleared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._onStamperUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub._updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.GiftEventDevHub.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventDevHub.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.GiftEventDevHub"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.GiftEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.createGiftEventHub

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID, eventSettings, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

## Relationships

- gui.gift_system.hubs - **IMPORTS** -> gui.gift_system.hubs.subsystems (Runtime module namespace reference)
- gui.gift_system.hubs.GiftEventDevHub - **INHERITS** -> gui.gift_system.hubs.base.hub_core.GiftEventBaseHub (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventDevHub - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventDevHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventDevHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs - **IMPORTS** -> gui.gift_system.hubs.dev (Runtime module namespace reference)
- gui.gift_system.hubs.GiftEventBaseHub - **INHERITS** -> gui.gift_system.hubs.base.hub_core.IGiftEventHub (Runtime class __bases__)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._createGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.getKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._onStamperUpdate (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.getSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._createKeeper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.processHistory (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.getMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.getGifter (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._onGifterResponse (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.isWebStateRequired (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.processMessage (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._isWebStateEnabled (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.reset (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.isHistoryRequired (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._isHistoryEnabled (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.isWebStateReceived (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.isHistoryReceived (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.getStamper (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._onKeeperCleared (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub.destroy (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._createMessenger (Runtime class dictionary)
- gui.gift_system.hubs.GiftEventBaseHub - **DECLARES_METHOD** -> gui.gift_system.hubs.GiftEventBaseHub._createStamper (Runtime class dictionary)
- gui.gift_system.hubs - **IMPORTS** -> gui.gift_system.hubs.base (Runtime module namespace reference)
- gui.gift_system.hubs - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.GiftEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)