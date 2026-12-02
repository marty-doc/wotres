# gui.lootbox_system.base.bonuses_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lootbox_system.base.bonuses_helpers
- **Objects:** 96
- **Updated:** 2026-12-02 11:14:31

## Objects

### gui.lootbox_system.base.bonuses_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/bonuses_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AwardsManager", 
    "EQUIPMENT_TYPES", 
    "ITEM_TYPE_INDICES", 
    "Money", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "REWARDS_GROUP_NAME_RES", 
    "RewardRowModel", 
    "RewardsGroup", 
    "_BONUSES", 
    "_getLootBoxBonuses", 
    "_groupBonuses", 
    "_mergeCompensations", 
    "backport", 
    "deepcopy", 
    "getGoodiesFilter", 
    "getItemByCompactDescr", 
    "getItemsFilter", 
    "getNonQuestBonuses", 
    "getTankmenFilter", 
    "getVehiclesFilter", 
    "isBattleBooster", 
    "isCrewBook", 
    "isOptionalDevice", 
    "izip_longest", 
    "listitems", 
    "mergeBonuses", 
    "namedtuple", 
    "noCompensation", 
    "packBonusGroups", 
    "packBonusModelAndTooltipData", 
    "parseIntCompactDescr", 
    "splitBonuses"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.bonusesLayoutUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.ITEM_TYPE_INDICES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### gui.lootbox_system.base.bonuses_helpers.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.REWARDS_GROUP_NAME_RES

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getRewardsCount", 
    "getRewardsType", 
    "rewards", 
    "setLabel", 
    "setRewardsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RewardsGroup(name, bonusTypes, bonuses, filterFuncs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusTypes", 
    "bonuses", 
    "filterFuncs", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RewardsGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RewardsGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonusTypes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.filterFuncs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.bonuses_helpers._getLootBoxBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers._groupBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, groupsLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers._mergeCompensations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.getGoodiesFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.lootbox_system.base.bonuses_helpers.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.getItemsFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.getTankmenFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokens)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_helpers.getVehiclesFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.bonuses_helpers.isBattleBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, itemCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.lootbox_system.base.bonuses_helpers.isCrewBook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.isOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.lootbox_system.base.bonuses_helpers.izip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.izip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.izip_longest"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.noCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.packBonusGroups

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.bonuses_helpers.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.rewards (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel._initialize (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsCount (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setRewardsCount (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_helpers - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_helpers.izip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.izip_longest - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.izip_longest.next (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.gold (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getShortage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.replace (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money._setValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.apply (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.eventCoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.equipCoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.iterallitems (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getNegative (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.hasMoney (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.get (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.bpcoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.replaceAll (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.iteritems (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.copy (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.crystal (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getPositive (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toAbs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getCurrency (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.isDefined (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.makeMoney (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.isCompound (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.extractMoneyDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money._Money__convert (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.isSet (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.currencies (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.exchange (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.makeFrom (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money._copy (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toNonNegative (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toDictsList (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toSignDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getSetCurrencies (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.Money.credits (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.items (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.toDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.Money.getSignValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.finalize (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.getRarity (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.init (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonusTypes (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup._make (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup._replace (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_METHOD** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup._asdict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup.filterFuncs (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup.name (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup - **DECLARES_PROPERTY** -> gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonuses (Runtime property descriptor)