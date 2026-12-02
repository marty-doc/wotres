# holiday_ops_common.configs.marketplace_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.configs.marketplace_config
- **Objects:** 29
- **Updated:** 2026-12-02 11:19:56

## Objects

### holiday_ops_common.configs.marketplace_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CEIL_EPSILON", 
    "Callable", 
    "CategoryItem", 
    "Dict", 
    "List", 
    "MarketplaceConfig", 
    "MarketplaceConsts", 
    "Optional", 
    "Union", 
    "absolute_import", 
    "ceil", 
    "lmap", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CEIL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1e-09

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_actionDiscountProcessors", 
    "_itemData", 
    "calculateDiscount", 
    "calculateDiscountForBuyReward", 
    "calculateDiscountForCheckPrevHOLevel", 
    "getActions", 
    "getID", 
    "getPrice", 
    "getTotalPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inventoryChecker, prevHOLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForBuyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForCheckPrevHOLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.CategoryItem.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.CategoryItem"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Dict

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

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.Dict"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.List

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

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.List"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_config", 
    "getCategory", 
    "getCategoryByID", 
    "getCategoryByName", 
    "getCategoryItem", 
    "getCategoryItems", 
    "getCategoryNameByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryNameByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.marketplace_config.MarketplaceConfig"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.MarketplaceConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.marketplace_config.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment, Resources and Configuration

### holiday_ops_common.configs.marketplace_config.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- holiday_ops_common.configs.marketplace_config.CategoryItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.getActions (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.getTotalPrice (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscount (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.getID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForBuyReward (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.calculateDiscountForCheckPrevHOLevel (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.CategoryItem - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.CategoryItem.getPrice (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.List - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.List._gorg (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategory (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItems (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByName (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryByID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryNameByID (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.MarketplaceConfig.getCategoryItem (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Callable - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.Callable._gorg (Runtime class dictionary)
- holiday_ops_common.configs.marketplace_config.MarketplaceConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.marketplace_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.marketplace_config.Dict._gorg (Runtime class dictionary)