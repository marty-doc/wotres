# resource_well.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.notification.listeners
- **Objects:** 63
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "IResourceWellController", 
    "NotificationPriorityLevel", 
    "Optional", 
    "PurchaseMode", 
    "R", 
    "ResourceWellListener", 
    "ResourceWellStartDecorator", 
    "SM_TYPE", 
    "SystemMessages", 
    "_NotificationListener", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "isFinishNotificationShown", 
    "isStartNotificationShown", 
    "logging", 
    "setFinishNotificationShown", 
    "setStartNotificationShown", 
    "text_styles"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, Progression and Economy

### resource_well.notification.listeners.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.notification.listeners.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### resource_well.notification.listeners.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### resource_well.notification.listeners.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.NotificationPriorityLevel"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.PurchaseMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ResourceWellListener__RESOURCE_WELL_MESSAGES", 
    "_ResourceWellListener__START_ENTITY_ID", 
    "_ResourceWellListener__checkPause", 
    "_ResourceWellListener__getSingleVehicleText", 
    "_ResourceWellListener__getTwoVehiclesText", 
    "_ResourceWellListener__onEventStateUpdated", 
    "_ResourceWellListener__pushEnabled", 
    "_ResourceWellListener__pushFinished", 
    "_ResourceWellListener__pushPaused", 
    "_ResourceWellListener__pushStarted", 
    "_ResourceWellListener__resourceWell", 
    "_ResourceWellListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__RESOURCE_WELL_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__checkPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getSingleVehicleText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getTwoVehiclesText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__onEventStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellStartDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResourceWellStartDecorator__makeEntity", 
    "_ResourceWellStartDecorator__makeSettings", 
    "getType"
  ], 
  "bases": [
    "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Python API and Object Model, Social Features and Communication

### resource_well.notification.listeners.ResourceWellStartDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners.ResourceWellStartDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners._NotificationListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners._NotificationListener.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners._NotificationListener"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives, Resources and Configuration

### resource_well.notification.listeners._NotificationListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners._NotificationListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.isFinishNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.isStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.setFinishNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.notification.listeners.setStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

## Relationships

- resource_well.notification.listeners.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.notification.listeners.PurchaseMode - **DECLARES_METHOD** -> resource_well.notification.listeners.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__onEventStateUpdated (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener.stop (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushPaused (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__checkPause (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushEnabled (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushFinished (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getTwoVehiclesText (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__getSingleVehicleText (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__RESOURCE_WELL_MESSAGES (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__tryNotify (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener.start (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellListener - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellListener._ResourceWellListener__pushStarted (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator - **INHERITS** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator (Runtime class __bases__)
- resource_well.notification.listeners.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings (Runtime class dictionary)
- resource_well.notification.listeners.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.listeners.ResourceWellStartDecorator.getType (Runtime class dictionary)
- resource_well.notification.listeners - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- resource_well.notification.listeners - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- resource_well.notification.listeners.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.notification.listeners.IResourceWellController.config (Runtime property descriptor)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.notification.listeners.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.listeners.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.notification.listeners - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.notification.listeners._NotificationListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.notification.listeners._NotificationListener - **DECLARES_METHOD** -> resource_well.notification.listeners._NotificationListener.start (Runtime class dictionary)
- resource_well.notification.listeners._NotificationListener - **DECLARES_METHOD** -> resource_well.notification.listeners._NotificationListener.request (Runtime class dictionary)
- resource_well.notification.listeners._NotificationListener - **DECLARES_METHOD** -> resource_well.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- resource_well.notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> resource_well.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- resource_well.notification.listeners - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)