# resource_well.gui.feature.resource

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.feature.resource
- **Objects:** 136
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.feature.resource

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/feature/resource.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BlueprintResource", 
    "BlueprintTypes", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "CurrencyResource", 
    "IItemsCache", 
    "IResourceWellController", 
    "IntelligenceBlueprintResource", 
    "NONE_NATION_NAME", 
    "NationalBlueprintResource", 
    "OrderedDict", 
    "Resource", 
    "ResourceType", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "_CURRENCY_TOOLTIPS", 
    "_INTELLIGENCE_BLUEPRINT", 
    "_RESOURCE_FACTORIES", 
    "_blueprintResourceFactory", 
    "_currencyResourceFactory", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getSorterByResourceType", 
    "iteritems", 
    "itervalues", 
    "makeIntelligenceCD", 
    "makeNationalCD", 
    "mergeResources", 
    "nations", 
    "processLoadingResources", 
    "processResourcesConfig", 
    "sortByResourceType", 
    "splitResourcesByType", 
    "str", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getTooltipSpecialArgs", 
    "inventoryCount", 
    "name", 
    "nation", 
    "tooltip"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.Resource"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource._getTooltipSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource.nation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintResource.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.BlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.Currency"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.CurrencyResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "inventoryCount", 
    "tooltip"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.Resource"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.CurrencyResource.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.CurrencyResource"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.CurrencyResource.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.CurrencyResource"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache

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

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### resource_well.gui.feature.resource.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController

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

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### resource_well.gui.feature.resource.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Progression and Economy

### resource_well.gui.feature.resource.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.feature.resource.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.feature.resource.IntelligenceBlueprintResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTooltipSpecialArgs", 
    "inventoryCount"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.BlueprintResource"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IntelligenceBlueprintResource._getTooltipSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.IntelligenceBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.IntelligenceBlueprintResource.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.IntelligenceBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NONE_NATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

none

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NationalBlueprintResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NationalBlueprintResource__getNation", 
    "_getTooltipSpecialArgs", 
    "inventoryCount", 
    "nation"
  ], 
  "bases": [
    "resource_well.gui.feature.resource.BlueprintResource"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NationalBlueprintResource._NationalBlueprintResource__getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NationalBlueprintResource._getTooltipSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NationalBlueprintResource.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.NationalBlueprintResource.nation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.NationalBlueprintResource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.OrderedDict"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_itemsCache", 
    "_resourceWell", 
    "balance", 
    "guiName", 
    "inventoryCount", 
    "limit", 
    "name", 
    "rate", 
    "tooltip", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.balance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.guiName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.limit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.rate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.Resource.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.Resource"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.ResourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BLUEPRINTS", 
    "CURRENCY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getMember"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.ResourceType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.ResourceType"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.ResourceType.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.ResourceType"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.feature.resource.TooltipData"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource._INTELLIGENCE_BLUEPRINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

intelligence

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource._blueprintResourceFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resources)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource._currencyResourceFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resources)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.getFragmentNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.getSorterByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.makeIntelligenceCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.makeNationalCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.mergeResources

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resource.processLoadingResources

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Platform and System Integration

### resource_well.gui.feature.resource.processResourcesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourcesConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well.gui.feature.resource.sortByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.splitResourcesByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resources)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface

### resource_well.gui.feature.resource.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.feature.resource.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource.str"
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- resource_well.gui.feature.resource.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- resource_well.gui.feature.resource.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.keys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.iteritems (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.update (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.pop (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.move_to_end (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.popitem (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.copy (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.iterkeys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.fromkeys (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.setdefault (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.items (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.clear (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.values (Runtime class dictionary)
- resource_well.gui.feature.resource.OrderedDict - **DECLARES_METHOD** -> resource_well.gui.feature.resource.OrderedDict.itervalues (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.IItemsCache.waitForSync (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.IItemsCache.items (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IItemsCache.update (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IItemsCache.fini (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IItemsCache.init (Runtime class dictionary)
- resource_well.gui.feature.resource.IItemsCache - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IItemsCache.onDisconnected (Runtime class dictionary)
- resource_well.gui.feature.resource.ResourceType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resource.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.resource.ResourceType._member_type_ (Runtime class dictionary)
- resource_well.gui.feature.resource.ResourceType - **DECLARES_METHOD** -> resource_well.gui.feature.resource.ResourceType.getMember (Runtime class dictionary)
- resource_well.gui.feature.resource.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.NationalBlueprintResource - **INHERITS** -> resource_well.gui.feature.resource.BlueprintResource (Runtime class __bases__)
- resource_well.gui.feature.resource.NationalBlueprintResource - **DECLARES_METHOD** -> resource_well.gui.feature.resource.NationalBlueprintResource._NationalBlueprintResource__getNation (Runtime class dictionary)
- resource_well.gui.feature.resource.NationalBlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.NationalBlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.NationalBlueprintResource - **DECLARES_METHOD** -> resource_well.gui.feature.resource.NationalBlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.NationalBlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.NationalBlueprintResource.nation (Runtime property descriptor)
- resource_well.gui.feature.resource.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.feature.resource.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.feature.resource - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- resource_well.gui.feature.resource.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.feature.resource.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resource.Currency.currencyExternalName (Runtime class dictionary)
- resource_well.gui.feature.resource.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resource.Currency.currencyInternalName (Runtime class dictionary)
- resource_well.gui.feature.resource.Currency - **DECLARES_METHOD** -> resource_well.gui.feature.resource.Currency.convertExternal (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_METHOD** -> resource_well.gui.feature.resource.TooltipData._make (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.TooltipData.specialArgs (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_METHOD** -> resource_well.gui.feature.resource.TooltipData._asdict (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.TooltipData.isSpecial (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_METHOD** -> resource_well.gui.feature.resource.TooltipData._replace (Runtime class dictionary)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.TooltipData.isWulfTooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.TooltipData.specialAlias (Runtime property descriptor)
- resource_well.gui.feature.resource.TooltipData - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.TooltipData.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource - **INHERITS** -> resource_well.gui.feature.resource.BlueprintResource (Runtime class __bases__)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.IntelligenceBlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.IntelligenceBlueprintResource - **DECLARES_METHOD** -> resource_well.gui.feature.resource.IntelligenceBlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.CurrencyResource - **INHERITS** -> resource_well.gui.feature.resource.Resource (Runtime class __bases__)
- resource_well.gui.feature.resource.CurrencyResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.CurrencyResource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.CurrencyResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.CurrencyResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource - **IMPORTS** -> nations (Runtime module namespace reference)
- resource_well.gui.feature.resource.Resource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.name (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.guiName (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.rate (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.limit (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.balance (Runtime property descriptor)
- resource_well.gui.feature.resource.Resource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.Resource.type (Runtime property descriptor)
- resource_well.gui.feature.resource - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.feature.resource.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.rpartition (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.endswith (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.splitlines (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.find (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.index (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.isprintable (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.format_map (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.rsplit (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.decode (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.split (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.encode (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.translate (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.startswith (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.replace (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.join (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.partition (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.rfind (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.maketrans (Runtime class dictionary)
- resource_well.gui.feature.resource.str - **DECLARES_METHOD** -> resource_well.gui.feature.resource.str.isidentifier (Runtime class dictionary)
- resource_well.gui.feature.resource - **IMPORTS** -> typing (Runtime module namespace reference)
- resource_well.gui.feature.resource.BlueprintResource - **INHERITS** -> resource_well.gui.feature.resource.Resource (Runtime class __bases__)
- resource_well.gui.feature.resource.BlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.BlueprintResource.name (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.BlueprintResource.inventoryCount (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource - **DECLARES_METHOD** -> resource_well.gui.feature.resource.BlueprintResource._getTooltipSpecialArgs (Runtime class dictionary)
- resource_well.gui.feature.resource.BlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.BlueprintResource.tooltip (Runtime property descriptor)
- resource_well.gui.feature.resource.BlueprintResource - **DECLARES_PROPERTY** -> resource_well.gui.feature.resource.BlueprintResource.nation (Runtime property descriptor)