# gui.game_control.extension_stubs.resource_well_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.extension_stubs.resource_well_controller
- **Objects:** 87
- **Updated:** 2026-12-02 11:05:19

## Objects

### gui.game_control.extension_stubs.resource_well_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/extension_stubs/resource_well_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Dict", 
    "Event", 
    "EventManager", 
    "IResourceWellController", 
    "List", 
    "Optional", 
    "ResourceWellController", 
    "Set", 
    "TYPE_CHECKING", 
    "_RESOURCE_WELL_CONFIG_STUB", 
    "_ResourceWellConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.extension_stubs.resource_well_controller.List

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.List"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "config", 
    "fini", 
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
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.extension_stubs.resource_well_controller.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller.Set"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.extension_stubs.resource_well_controller._RESOURCE_WELL_CONFIG_STUB

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "isEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "season", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "finishTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remindTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewards", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "startTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "infoPageUrl", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ResourceWellConfig(isEnabled, season, finishTime, remindTime, rewards, startTime, infoPageUrl)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "finishTime", 
    "infoPageUrl", 
    "isEnabled", 
    "remindTime", 
    "rewards", 
    "season", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ResourceWellConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ResourceWellConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.infoPageUrl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.remindTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.season

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_control.extension_stubs.resource_well_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **INHERITS** -> skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isFinished (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLimit (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isNotStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.fini (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getBalance (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardsOver (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isActive (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardReceived (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isPaused (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.getRewardSequence (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.config (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.ResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Set - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.Set._gorg (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig (Instance found in module global namespace)
- gui.game_control.extension_stubs.resource_well_controller.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.List - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.List._gorg (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.rewards (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._make (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.season (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._replace (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig._asdict (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.startTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.finishTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.remindTime (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.isEnabled (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller._ResourceWellConfig.infoPageUrl (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Dict - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.Dict._gorg (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isNotStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isStarted (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_PROPERTY** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.config (Runtime property descriptor)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isFinished (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardLimit (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardsOver (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getBalance (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isActive (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getRewardSequence (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardReceived (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isPaused (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.IResourceWellController - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- gui.game_control.extension_stubs.resource_well_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.extension_stubs.resource_well_controller.Event - **DECLARES_METHOD** -> gui.game_control.extension_stubs.resource_well_controller.Event.clear (Runtime class dictionary)