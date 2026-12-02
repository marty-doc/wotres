# gui.server_events.parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.parsers
- **Objects:** 94
- **Updated:** 2026-12-02 11:16:17

## Objects

### gui.server_events.parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountRequirements", 
    "BonusConditions", 
    "CLASS_TYPE", 
    "ConditionsParser", 
    "CumulativeResult", 
    "IItemsCache", 
    "MapsTrainingPostBattleConditions", 
    "PostBattleConditions", 
    "PreBattleConditions", 
    "REQ_CRITERIA", 
    "SoftException", 
    "TokenQuestAccountRequirements", 
    "VehicleRequirements", 
    "conditions", 
    "dependency", 
    "formatters", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getTokens", 
    "hasIGRCondition", 
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements.clearItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements.hasIGRCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.AccountRequirements.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_handleCondition", 
    "getBonusLimit", 
    "getGroupByValue", 
    "getProgress", 
    "isDaily", 
    "isGroupProgressCompleted", 
    "isInRow", 
    "isWeekly", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.getBonusLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.getGroupByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.isDaily

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.isGroupProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.isInRow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.BonusConditions.isWeekly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.BonusConditions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CLASS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CONDITION", 
    "CONDITION_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOGICAL_OPS", 
    "NEGATIVE_OP", 
    "_ConditionsParser__forEachNode", 
    "_handleCondition", 
    "_parse", 
    "_parseNode", 
    "clearCache", 
    "forEachNodeInTree", 
    "getConditions", 
    "getSection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser._ConditionsParser__forEachNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, XML and Game Configuration

### gui.server_events.parsers.ConditionsParser._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser._parseNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, XML and Game Configuration

### gui.server_events.parsers.ConditionsParser.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser.forEachNodeInTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, XML and Game Configuration

### gui.server_events.parsers.ConditionsParser.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.ConditionsParser.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.ConditionsParser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.parsers.CumulativeResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CumulativeResult__getLabelString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getBonusData", 
    "getKey", 
    "getTotalValue", 
    "getUserString", 
    "keyName"
  ], 
  "bases": [
    "gui.server_events.conditions.Cumulativable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult._CumulativeResult__getLabelString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult.getBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult.getTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult.getUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.CumulativeResult.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.CumulativeResult"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.parsers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.MapsTrainingPostBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.PostBattleConditions"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.server_events.parsers.MapsTrainingPostBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.MapsTrainingPostBattleConditions"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.server_events.parsers.PostBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.PostBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.PostBattleConditions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.PreBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.PreBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.PreBattleConditions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.parsers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.parsers.TokenQuestAccountRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.AccountRequirements"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.parsers.TokenQuestAccountRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.TokenQuestAccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.parsers.VehicleRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getSuitableVehicles", 
    "isAnyVehicleAcceptable", 
    "isAvailable", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.VehicleRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.VehicleRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.VehicleRequirements.clearItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.VehicleRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.VehicleRequirements.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.VehicleRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.VehicleRequirements.isAnyVehicleAcceptable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.VehicleRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.parsers.VehicleRequirements.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.parsers.VehicleRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

## Relationships

- gui.server_events.parsers.BonusConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.isInRow (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.isGroupProgressCompleted (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.getGroupByValue (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.isDaily (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.getProgress (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.getBonusLimit (Runtime class dictionary)
- gui.server_events.parsers.BonusConditions - **DECLARES_METHOD** -> gui.server_events.parsers.BonusConditions.isWeekly (Runtime class dictionary)
- gui.server_events.parsers.TokenQuestAccountRequirements - **INHERITS** -> gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- gui.server_events.parsers.TokenQuestAccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.TokenQuestAccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.VehicleRequirements.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.VehicleRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.VehicleRequirements.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.VehicleRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.VehicleRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.parsers.CLASS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.parsers.MapsTrainingPostBattleConditions - **INHERITS** -> gui.server_events.parsers.PostBattleConditions (Runtime class __bases__)
- gui.server_events.parsers.MapsTrainingPostBattleConditions - **DECLARES_METHOD** -> gui.server_events.parsers.MapsTrainingPostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.PreBattleConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.PreBattleConditions - **DECLARES_METHOD** -> gui.server_events.parsers.PreBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser.getSection (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser.clearCache (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser._ConditionsParser__forEachNode (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser.getConditions (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser._parse (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser._parseNode (Runtime class dictionary)
- gui.server_events.parsers.ConditionsParser - **DECLARES_METHOD** -> gui.server_events.parsers.ConditionsParser.forEachNodeInTree (Runtime class dictionary)
- gui.server_events.parsers - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.parsers - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.server_events.parsers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.parsers.PostBattleConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.PostBattleConditions - **DECLARES_METHOD** -> gui.server_events.parsers.PostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.parsers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.parsers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.parsers.IItemsCache.items (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.parsers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.parsers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.parsers.IItemsCache.update (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.parsers.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.parsers.IItemsCache.init (Runtime class dictionary)
- gui.server_events.parsers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.parsers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.parsers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.server_events.parsers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.parsers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.server_events.parsers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.parsers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.parsers.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.AccountRequirements.getTokens (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.AccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.AccountRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- gui.server_events.parsers.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.parsers.AccountRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.parsers - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)
- gui.server_events.parsers.CumulativeResult - **INHERITS** -> gui.server_events.conditions.Cumulativable (Runtime class __bases__)
- gui.server_events.parsers.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.parsers.CumulativeResult.getUserString (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.parsers.CumulativeResult.getBonusData (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.parsers.CumulativeResult.getTotalValue (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult - **DECLARES_PROPERTY** -> gui.server_events.parsers.CumulativeResult.keyName (Runtime property descriptor)
- gui.server_events.parsers.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.parsers.CumulativeResult.getKey (Runtime class dictionary)
- gui.server_events.parsers.CumulativeResult - **DECLARES_METHOD** -> gui.server_events.parsers.CumulativeResult._CumulativeResult__getLabelString (Runtime class dictionary)