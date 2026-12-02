# resource_well.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.messenger.formatters.service_channel
- **Objects:** 73
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "IResourceWellController", 
    "MessageData", 
    "PurchaseMode", 
    "R", 
    "ResourceWellLockButtonDecorator", 
    "ResourceWellNoVehiclesFormatter", 
    "ResourceWellRewardFormatter", 
    "TimeFormatter", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "text_styles", 
    "time_utils"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController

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

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Progression and Economy, Resources and Configuration

### resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Resources and Configuration

### resource_well.messenger.formatters.service_channel.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Resources and Configuration

### resource_well.messenger.formatters.service_channel.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### resource_well.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### resource_well.messenger.formatters.service_channel.PurchaseMode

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

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Social Features and Communication, Store and Purchases

### resource_well.messenger.formatters.service_channel.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Social Features and Communication, Store and Purchases

### resource_well.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResourceWellLockButtonDecorator__resourceWell", 
    "_ResourceWellLockButtonDecorator__update", 
    "_ResourceWellLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Resources and Configuration

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResourceWellNoVehiclesFormatter__BUTTON_TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__R_MESSAGES", 
    "_ResourceWellNoVehiclesFormatter__TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter._ResourceWellNoVehiclesFormatter__R_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResourceWellRewardFormatter__R_MESSAGES", 
    "_ResourceWellRewardFormatter__TEMPLATE", 
    "_ResourceWellRewardFormatter__getAdditionalMessage", 
    "_ResourceWellRewardFormatter__getMainMessage", 
    "_ResourceWellRewardFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__R_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._waitForSyncItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.formatters.service_channel.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Social Features and Communication

## Relationships

- resource_well.messenger.formatters.service_channel.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.PurchaseMode - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__R_MESSAGES (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter.format (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._make (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellLockButtonDecorator.clear (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> resource_well.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> resource_well.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter._ResourceWellNoVehiclesFormatter__R_MESSAGES (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.ResourceWellNoVehiclesFormatter.format (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.messenger.formatters.service_channel.IResourceWellController.config (Runtime property descriptor)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.IResourceWellController - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter - **DECLARES_METHOD** -> resource_well.messenger.formatters.service_channel.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)