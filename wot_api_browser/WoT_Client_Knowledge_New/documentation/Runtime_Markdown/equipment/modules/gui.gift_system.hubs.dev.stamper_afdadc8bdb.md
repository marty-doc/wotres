# gui.gift_system.hubs.dev.stamper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.dev.stamper
- **Objects:** 15
- **Updated:** 2026-12-02 11:05:50

## Objects

### gui.gift_system.hubs.dev.stamper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/dev/stamper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DEV_STAMP_CODE", 
    "GiftEventBaseStamper", 
    "GiftEventDevStamper", 
    "_logger", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.DEV_STAMP_CODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

giftSystem_1_devStamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper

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

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._isNotificationsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.getStampCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stampName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.isBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.wasBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.stamper.GiftEventDevStamper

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

### gui.gift_system.hubs.dev.stamper._logger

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

- gui.gift_system.hubs.dev.stamper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.stamper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **INHERITS** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventDevStamper - **INHERITS** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper (Runtime class __bases__)