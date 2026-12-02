# gui.gift_system.hubs.base.stamper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.base.stamper
- **Objects:** 29
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.base.stamper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/base/stamper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseHubSubsystem", 
    "GiftEventBaseStamper", 
    "IGiftEventStamper", 
    "IItemsCache", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_settings", 
    "destroy", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.BaseHubSubsystem.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.BaseHubSubsystem"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper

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

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._isNotificationsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.getStampCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stampName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.isBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.wasBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IGiftEventStamper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.getStampCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stampName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.isBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IGiftEventStamper.wasBalanceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.gift_system.hubs.base.stamper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.hubs.base.stamper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.stamper.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

## Relationships

- gui.gift_system.hubs.base.stamper.BaseHubSubsystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.BaseHubSubsystem.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.BaseHubSubsystem.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.BaseHubSubsystem - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.BaseHubSubsystem.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **INHERITS** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.GiftEventBaseStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IGiftEventStamper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IGiftEventStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.gift_system.hubs.base.stamper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.base.stamper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_PROPERTY** -> gui.gift_system.hubs.base.stamper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_PROPERTY** -> gui.gift_system.hubs.base.stamper.IItemsCache.items (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_PROPERTY** -> gui.gift_system.hubs.base.stamper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IItemsCache.update (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IItemsCache.fini (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IItemsCache.init (Runtime class dictionary)
- gui.gift_system.hubs.base.stamper.IItemsCache - **DECLARES_METHOD** -> gui.gift_system.hubs.base.stamper.IItemsCache.onDisconnected (Runtime class dictionary)