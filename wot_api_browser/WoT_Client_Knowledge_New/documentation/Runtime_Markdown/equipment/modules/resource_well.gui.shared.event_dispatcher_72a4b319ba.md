# resource_well.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.shared.event_dispatcher
- **Objects:** 84
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AsyncReturn", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "IResourceWellController", 
    "List", 
    "Optional", 
    "PurchaseMode", 
    "R", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VIEW_ALIAS", 
    "WindowNotificationCommand", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getRewardVehiclesInInventory", 
    "logging", 
    "openInfoPageScreen", 
    "showBrowserOverlayView", 
    "showMainWindow", 
    "showNextSerialVehiclesConfirm", 
    "showResourceWellAwardWindow", 
    "showResourceWellNoVehiclesConfirm", 
    "showResourceWellVehiclePreview", 
    "showResourcesLoadingConfirm", 
    "showResourcesLoadingWindow", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Localization and Text

### resource_well.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Logging and Diagnostics

### resource_well.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Platform and System Integration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Matchmaker and Matchmaking

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.List"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.PurchaseMode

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

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.Tuple"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### resource_well.gui.shared.event_dispatcher._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.getRewardVehiclesInInventory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.openInfoPageScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.showMainWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.showNextSerialVehiclesConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Vehicles

### resource_well.gui.shared.event_dispatcher.showResourceWellAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.showResourceWellNoVehiclesConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Vehicles

### resource_well.gui.shared.event_dispatcher.showResourceWellVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.showResourcesLoadingConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface

### resource_well.gui.shared.event_dispatcher.showResourcesLoadingWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Events and Handlers

### resource_well.gui.shared.event_dispatcher.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.shared.event_dispatcher.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

## Relationships

- resource_well.gui.shared.event_dispatcher.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.PurchaseMode - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.List - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.List._gorg (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher - **IMPORTS** -> logging (Runtime module namespace reference)
- resource_well.gui.shared.event_dispatcher.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.Tuple - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.Tuple._gorg (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- resource_well.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> resource_well.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)