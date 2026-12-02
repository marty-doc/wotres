# gui.server_events.modifiers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.modifiers
- **Objects:** 308
- **Updated:** 2026-12-02 11:16:17

## Objects

### gui.server_events.modifiers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/modifiers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 109, 
  "attribute_names": [
    "ABCMeta", 
    "ACTION_MODIFIER_TYPE", 
    "ACTION_SECTION_TYPE", 
    "ActionModifier", 
    "BoosterPriceMul", 
    "BoosterPriceSet", 
    "BoostersPriceAll", 
    "C11nPriceGroupPriceAll", 
    "C11nPriceGroupPriceByTagMul", 
    "C11nPriceGroupPriceMul", 
    "C11nPriceGroupPriceSet", 
    "CONST_CONTAINER", 
    "Currency", 
    "EconomicsMul", 
    "EconomicsSet", 
    "EquipmentPriceAll", 
    "EquipmentPriceMul", 
    "EquipmentPriceSet", 
    "EventStateModifier", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LobbyHeaderTabCounterModifier", 
    "MONEY_UNDEFINED", 
    "MarathonEventModifier", 
    "OptDevicePriceAll", 
    "OptDevicePriceMul", 
    "OptDevicePriceSet", 
    "REQ_CRITERIA", 
    "ReferralModifier", 
    "ShellPriceAll", 
    "ShellPriceMul", 
    "ShellPriceNation", 
    "ShellPriceSet", 
    "TradeInModifier", 
    "VehPriceAll", 
    "VehPriceCond", 
    "VehPriceMul", 
    "VehPriceNation", 
    "VehPriceSet", 
    "VehRentPriceAll", 
    "VehRentPriceCond", 
    "VehRentPriceMul", 
    "VehRentPriceNation", 
    "VehRentPriceSet", 
    "VehSellPriceSet", 
    "_ActionDiscountValue", 
    "_BoosterPrice", 
    "_BuyPriceMul", 
    "_BuyPriceSet", 
    "_C11nPrice", 
    "_COMMON_CRITERIA", 
    "_DT", 
    "_DiscountsListAction", 
    "_ECONOMICS_SET_EXCLUDE_IN_GUI", 
    "_ECONOMICS_SET_EXCLUDE_IN_PARCING", 
    "_EquipmentPrice", 
    "_ItemsPrice", 
    "_ItemsPriceAll", 
    "_MODIFIERS", 
    "_MODIFIERS_DICT", 
    "_MODIFIERS_ORDER", 
    "_MULTIPLIER", 
    "_OptDevicePrice", 
    "_ParamContext", 
    "_PriceOpAbstract", 
    "_RentPriceMul", 
    "_RentPriceSet", 
    "_SellPriceMul", 
    "_ShellPrice", 
    "_SplitByCurrency", 
    "_VEH_TYPE_IDX", 
    "_VEH_TYPE_NAME", 
    "_VehiclePrice", 
    "_VehicleRentPrice", 
    "_freeze", 
    "_g_cache", 
    "_getDiscountByMultiplier", 
    "_getDiscountByValue", 
    "_getPercentDiscountByMultiplier", 
    "_getPercentDiscountByValue", 
    "_prepareVehData", 
    "abstractmethod", 
    "bwr", 
    "clearModifiersCache", 
    "compareModifiers", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "formatters", 
    "getActionPrc", 
    "getModifierObj", 
    "makeRentID", 
    "namedtuple", 
    "nations", 
    "operator", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.modifiers.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ACTION_MODIFIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABILITY", 
    "DISCOUNT", 
    "RENT", 
    "SELLING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ACTION_SECTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ALL_BOOSTERS", 
    "BOOSTER", 
    "CUSTOMIZATION", 
    "ECONOMICS", 
    "ITEM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.modifiers.ActionModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_calcDiscountValue", 
    "_calculateDiscount", 
    "_parse", 
    "getDefaultDiscountType", 
    "getDefaultParamValue", 
    "getItemType", 
    "getName", 
    "getParamName", 
    "getParamValue", 
    "getParams", 
    "getSection", 
    "getType", 
    "getValues", 
    "packDiscounts", 
    "parse", 
    "splitModifiers", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier._calcDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier._calculateDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getDefaultDiscountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getDefaultParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.modifiers.ActionModifier.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.splitModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ActionModifier.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ActionModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoosterPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._BoosterPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoosterPriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.BoosterPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoosterPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._BoosterPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoostersPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getConditionResult", 
    "_getRequestCriteria", 
    "goodiesCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoostersPriceAll._getConditionResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, goldPriceMult, creditsPriceMult, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.BoostersPriceAll._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers.BoostersPriceAll.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceAll.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_parse"
  ], 
  "bases": [
    "gui.server_events.modifiers.C11nPriceGroupPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._C11nPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.C11nPriceGroupPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._C11nPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.Currency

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.Currency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers.EconomicsMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_calcCustomizationDiscountValue", 
    "_calcDiscountValue", 
    "_makeParamCtx"
  ], 
  "bases": [
    "gui.server_events.modifiers.EconomicsSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsMul._calcCustomizationDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsMul"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsMul._calcDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsMul._makeParamCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_calcCustomizationDiscountValue", 
    "_calculateDiscount", 
    "_calculateModifier", 
    "_extractCurrency", 
    "_makeParamCtx", 
    "_parse", 
    "getParamName", 
    "getParamValue", 
    "getValues", 
    "handlerBerthsPrices", 
    "handlerChangeRoleCost", 
    "handlerClanCreationCost", 
    "handlerCreditsDropSkillsCost", 
    "handlerCreditsTankmanCost", 
    "handlerExchangeRate", 
    "handlerExchangeRateForShellsAndEqs", 
    "handlerFreeXPConversionDiscrecity", 
    "handlerFreeXPToTManXPRate", 
    "handlerGoldDropSkillsCost", 
    "handlerGoldTankmanCost", 
    "handlerPaidDeluxeRemovalCost", 
    "handlerPaidRemovalCost", 
    "handlerPremiumPacket1", 
    "handlerPremiumPacket14", 
    "handlerPremiumPacket180", 
    "handlerPremiumPacket3", 
    "handlerPremiumPacket30", 
    "handlerPremiumPacket360", 
    "handlerPremiumPacket7", 
    "handlerPremiumPacket90", 
    "handlerSlotsPrices", 
    "handlerTradeInSellPriceFactor", 
    "handlerWinXPFactorMode", 
    "itemsCache", 
    "packDiscounts", 
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet._calcCustomizationDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet._calculateDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet._calculateModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet._extractCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers.EconomicsSet._makeParamCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet.getParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerBerthsPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerChangeRoleCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerClanCreationCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerCreditsDropSkillsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Crew and Skills, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerCreditsTankmanCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Progression and Economy

### gui.server_events.modifiers.EconomicsSet.handlerExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerExchangeRateForShellsAndEqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Ballistics and Shells, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerFreeXPConversionDiscrecity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerFreeXPToTManXPRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerGoldDropSkillsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Crew and Skills, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerGoldTankmanCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### gui.server_events.modifiers.EconomicsSet.handlerPaidDeluxeRemovalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerPaidRemovalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket14

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket180

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket30

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket360

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket7

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket90

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Networking and Protocols

### gui.server_events.modifiers.EconomicsSet.handlerSlotsPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerTradeInSellPriceFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.handlerWinXPFactorMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.server_events.modifiers.EconomicsSet.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EconomicsSet.splitModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EconomicsSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EquipmentPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._SplitByCurrency", 
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EquipmentPriceAll._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EquipmentPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers.EquipmentPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._EquipmentPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EquipmentPriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EquipmentPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EquipmentPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._EquipmentPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EventStateModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getState"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.EventStateModifier.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.EventStateModifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.modifiers.IItemsCache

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

### gui.server_events.modifiers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.modifiers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAlias", 
    "getCounterValue"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.LobbyHeaderTabCounterModifier"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getCounterValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.LobbyHeaderTabCounterModifier"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.MarathonEventModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.OptDevicePriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.OptDevicePriceAll._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.OptDevicePriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers.OptDevicePriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._OptDevicePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.OptDevicePriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.OptDevicePriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.OptDevicePriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._OptDevicePrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA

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

### gui.server_events.modifiers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers.ReferralModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._SplitByCurrency", 
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceAll._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ShellPriceAll"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._ShellPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ShellPriceMul"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ShellPriceAll"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceNation.splitModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.ShellPriceNation"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.ShellPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ShellPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.TradeInModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceCond

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getConditionResult", 
    "_getRequestCriteria", 
    "_parse"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceCond._getConditionResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldPriceMult, creditsPriceMult, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehPriceCond"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceCond._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehPriceCond"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers.VehPriceCond._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehPriceCond"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceMul._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceCond

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getConditionResult"
  ], 
  "bases": [
    "gui.server_events.modifiers.VehPriceCond", 
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceCond._getConditionResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldPriceMult, creditsPriceMult, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehRentPriceCond"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.VehPriceMul", 
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceNation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_RENT_PACKAGES_COUNT", 
    "_getMultName", 
    "_getParamName", 
    "_parse", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceSet._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceSet._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceSet._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehRentPriceSet.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehSellPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getMultName", 
    "_parse", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._SellPriceMul"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehSellPriceSet._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehSellPriceSet._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.VehSellPriceSet.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActionDiscountValue(discountName, discountValue, discountType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "discountName", 
    "discountType", 
    "discountValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActionDiscountValue object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActionDiscountValue object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue.discountName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue.discountType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ActionDiscountValue.discountValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "_getRequestCriteria", 
    "_makeResultItem", 
    "getValues", 
    "goodiesCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._DiscountsListAction", 
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers._BoosterPrice._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strBoosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BoosterPrice.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BoosterPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BuyPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BuyPriceMul._getDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BuyPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BuyPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._BuyPriceSet._getDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._BuyPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._C11nPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_parse", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._C11nPrice._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._C11nPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._C11nPrice._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._C11nPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._C11nPrice._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._C11nPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._COMMON_CRITERIA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem", 
    "_parse", 
    "getDefaultDiscountType", 
    "getDefaultParamValue", 
    "getValues"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction.getDefaultDiscountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction.getDefaultParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._DiscountsListAction.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._EquipmentPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._EquipmentPrice._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eqName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._EquipmentPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._DiscountsListAction", 
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPrice._getMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPrice._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPrice._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPrice.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getConditionResult", 
    "_getCreditsMultName", 
    "_getGoldMultName", 
    "_getNationName", 
    "_getRequestCriteria", 
    "_packMultiplier", 
    "_parse", 
    "getValues", 
    "itemsCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll._getConditionResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, goldPriceMult, creditsPriceMult, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll._getCreditsMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._ItemsPriceAll._getGoldMultName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll._getNationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.modifiers._ItemsPriceAll._packMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, multName, multVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ItemsPriceAll.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._MULTIPLIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Multiplier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._OptDevicePrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._OptDevicePrice._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, devName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._OptDevicePrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ParamContext__currency", 
    "_ParamContext__isMultiplier", 
    "_ParamContext__name", 
    "_ParamContext__value", 
    "getCurrency", 
    "getName", 
    "getValue", 
    "hasCurrency", 
    "isMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._ParamContext.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ParamContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._ParamContext.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ParamContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._ParamContext.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ParamContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._ParamContext.hasCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ParamContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._ParamContext.isMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ParamContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.modifiers._PriceOpAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDiscountParams", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._PriceOpAbstract._getDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._PriceOpAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._RentPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._RentPriceMul._getDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._RentPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._RentPriceSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getRentDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._RentPriceSet._getRentDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, package, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._RentPriceSet"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._SellPriceMul

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._SellPriceMul._getDiscountParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._SellPriceMul"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ShellPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ShellPrice._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ShellPrice"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ShellPrice._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ShellPrice"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._ShellPrice._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._ShellPrice"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._SplitByCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultParamValue", 
    "getParamName", 
    "setParamName", 
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._SplitByCurrency.getDefaultParamValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._SplitByCurrency.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._SplitByCurrency.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._SplitByCurrency.splitModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.modifiers._VEH_TYPE_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._VEH_TYPE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._VehiclePrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehiclePrice._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehiclePrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehiclePrice._getParamPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehiclePrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehiclePrice._makeResultItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehiclePrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehiclePrice.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehiclePrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehicleRentPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_parse", 
    "getValues", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehicleRentPrice._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehicleRentPrice.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._VehicleRentPrice.packDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.modifiers._freeze

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._getDiscountByMultiplier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mult, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._getDiscountByValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._getPercentDiscountByMultiplier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mult, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._getPercentDiscountByValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers._prepareVehData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.bwr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.clearModifiersCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.compareModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modName1, modName2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.modifiers.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.getActionPrc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, defaultPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.getModifierObj

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.makeRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentType, packageID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.modifiers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.modifiers._PriceOpAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers._PriceOpAbstract - **DECLARES_METHOD** -> gui.server_events.modifiers._PriceOpAbstract._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getParamName (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.update (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getValues (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.parse (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getItemType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier._calculateDiscount (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getSection (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getParams (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getName (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier._calcDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getDefaultDiscountType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier._parse (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.ActionModifier.getParamValue (Runtime class dictionary)
- gui.server_events.modifiers._SellPriceMul - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._SellPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers._SellPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice - **INHERITS** -> gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._VehiclePrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehiclePrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehiclePrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehiclePrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehiclePrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._getNationName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._getGoldMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._packMultiplier (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll.getValues (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._getCreditsMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll._parse (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceCond - **INHERITS** -> gui.server_events.modifiers.VehPriceCond (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond - **INHERITS** -> gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond - **INHERITS** -> gui.server_events.modifiers._RentPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond - **DECLARES_METHOD** -> gui.server_events.modifiers.VehRentPriceCond._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.BoostersPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.BoostersPriceAll._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.BoostersPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.BoostersPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceNation - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers._BoosterPrice - **INHERITS** -> gui.server_events.modifiers._DiscountsListAction (Runtime class __bases__)
- gui.server_events.modifiers._BoosterPrice - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice.getValues (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._BoosterPrice._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._SplitByCurrency - **DECLARES_METHOD** -> gui.server_events.modifiers._SplitByCurrency.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency - **DECLARES_METHOD** -> gui.server_events.modifiers._SplitByCurrency.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency - **DECLARES_METHOD** -> gui.server_events.modifiers._SplitByCurrency.getParamName (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency - **DECLARES_METHOD** -> gui.server_events.modifiers._SplitByCurrency.setParamName (Runtime class dictionary)
- gui.server_events.modifiers.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.server_events.modifiers.ABCMeta - **DECLARES_METHOD** -> gui.server_events.modifiers.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.modifiers.ABCMeta - **DECLARES_METHOD** -> gui.server_events.modifiers.ABCMeta.register (Runtime class dictionary)
- gui.server_events.modifiers.ACTION_MODIFIER_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceNation - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.fini (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.clear (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.init (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.server_events.modifiers.ShellPriceAll - **INHERITS** -> gui.server_events.modifiers._SplitByCurrency (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.ShellPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.OptDevicePriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceAll - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.OptDevicePriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.BoosterPriceMul - **INHERITS** -> gui.server_events.modifiers._BoosterPrice (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.BoosterPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.getParamName (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerGoldTankmanCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._calculateDiscount (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.getValues (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerChangeRoleCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPaidDeluxeRemovalCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerClanCreationCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerExchangeRateForShellsAndEqs (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerBerthsPrices (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerTradeInSellPriceFactor (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._makeParamCtx (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket30 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket14 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._extractCurrency (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket180 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._calculateModifier (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerGoldDropSkillsCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerExchangeRate (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerFreeXPToTManXPRate (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket7 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket1 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket3 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket90 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerWinXPFactorMode (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket360 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerSlotsPrices (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerCreditsTankmanCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._calcCustomizationDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerCreditsDropSkillsCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerPaidRemovalCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.handlerFreeXPConversionDiscrecity (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsSet.getParamValue (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceMul - **INHERITS** -> gui.server_events.modifiers.VehPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceMul - **INHERITS** -> gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceMul - **INHERITS** -> gui.server_events.modifiers._RentPriceMul (Runtime class __bases__)
- gui.server_events.modifiers._ActionDiscountValue - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_METHOD** -> gui.server_events.modifiers._ActionDiscountValue._make (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_METHOD** -> gui.server_events.modifiers._ActionDiscountValue._replace (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_METHOD** -> gui.server_events.modifiers._ActionDiscountValue._asdict (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_PROPERTY** -> gui.server_events.modifiers._ActionDiscountValue.discountName (Runtime property descriptor)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_PROPERTY** -> gui.server_events.modifiers._ActionDiscountValue.discountType (Runtime property descriptor)
- gui.server_events.modifiers._ActionDiscountValue - **DECLARES_PROPERTY** -> gui.server_events.modifiers._ActionDiscountValue.discountValue (Runtime property descriptor)
- gui.server_events.modifiers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.modifiers._DiscountsListAction - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction.getValues (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction.getDefaultDiscountType (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction - **DECLARES_METHOD** -> gui.server_events.modifiers._DiscountsListAction._parse (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul - **INHERITS** -> gui.server_events.modifiers.EconomicsSet (Runtime class __bases__)
- gui.server_events.modifiers.EconomicsMul - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsMul._calcCustomizationDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsMul._makeParamCtx (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul - **DECLARES_METHOD** -> gui.server_events.modifiers.EconomicsMul._calcDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceMul - **INHERITS** -> gui.server_events.modifiers._C11nPrice (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.C11nPriceGroupPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice - **INHERITS** -> gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers._VehicleRentPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehicleRentPrice._parse (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehicleRentPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._VehicleRentPrice.getValues (Runtime class dictionary)
- gui.server_events.modifiers._EquipmentPrice - **INHERITS** -> gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._EquipmentPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._EquipmentPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceSet - **INHERITS** -> gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceMul - **INHERITS** -> gui.server_events.modifiers._ShellPrice (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.ShellPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.server_events.modifiers.VehPriceMul - **INHERITS** -> gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.VehPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul - **INHERITS** -> gui.server_events.modifiers.C11nPriceGroupPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul - **DECLARES_METHOD** -> gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamName (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul - **DECLARES_METHOD** -> gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._parse (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul - **DECLARES_METHOD** -> gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.modifiers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.server_events.modifiers.EquipmentPriceSet - **INHERITS** -> gui.server_events.modifiers._EquipmentPrice (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceSet - **INHERITS** -> gui.server_events.modifiers._BoosterPrice (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceSet - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers._BuyPriceSet._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.server_events.modifiers.EquipmentPriceMul - **INHERITS** -> gui.server_events.modifiers._EquipmentPrice (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.EquipmentPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.EquipmentPriceAll - **INHERITS** -> gui.server_events.modifiers._SplitByCurrency (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.EquipmentPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.server_events.modifiers.TradeInModifier - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.ACTION_SECTION_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers._C11nPrice - **INHERITS** -> gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._C11nPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._C11nPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._C11nPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._C11nPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._C11nPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._C11nPrice._parse (Runtime class dictionary)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getAlias (Runtime class dictionary)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getCounterValue (Runtime class dictionary)
- gui.server_events.modifiers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.Currency - **DECLARES_METHOD** -> gui.server_events.modifiers.Currency.currencyExternalName (Runtime class dictionary)
- gui.server_events.modifiers.Currency - **DECLARES_METHOD** -> gui.server_events.modifiers.Currency.currencyInternalName (Runtime class dictionary)
- gui.server_events.modifiers.Currency - **DECLARES_METHOD** -> gui.server_events.modifiers.Currency.convertExternal (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers._ParamContext - **DECLARES_METHOD** -> gui.server_events.modifiers._ParamContext.getName (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext - **DECLARES_METHOD** -> gui.server_events.modifiers._ParamContext.getCurrency (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext - **DECLARES_METHOD** -> gui.server_events.modifiers._ParamContext.getValue (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext - **DECLARES_METHOD** -> gui.server_events.modifiers._ParamContext.isMultiplier (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext - **DECLARES_METHOD** -> gui.server_events.modifiers._ParamContext.hasCurrency (Runtime class dictionary)
- gui.server_events.modifiers.OptDevicePriceSet - **INHERITS** -> gui.server_events.modifiers._OptDevicePrice (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceNation - **INHERITS** -> gui.server_events.modifiers.ShellPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceNation - **DECLARES_METHOD** -> gui.server_events.modifiers.ShellPriceNation.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers._OptDevicePrice - **INHERITS** -> gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._OptDevicePrice - **DECLARES_METHOD** -> gui.server_events.modifiers._OptDevicePrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._RentPriceMul - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._RentPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers._RentPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.server_events.modifiers.defaultdict - **DECLARES_METHOD** -> gui.server_events.modifiers.defaultdict.copy (Runtime class dictionary)
- gui.server_events.modifiers.bwr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceMul - **INHERITS** -> gui.server_events.modifiers._OptDevicePrice (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceMul - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers.OptDevicePriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._RentPriceSet - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._RentPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers._RentPriceSet._getRentDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet - **INHERITS** -> gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehSellPriceSet - **INHERITS** -> gui.server_events.modifiers._SellPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehSellPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehSellPriceSet._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehSellPriceSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehSellPriceSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceMul - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceMul - **DECLARES_METHOD** -> gui.server_events.modifiers._BuyPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.modifiers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.modifiers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.modifiers.IItemsCache.items (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.modifiers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IItemsCache.update (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IItemsCache.init (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache - **DECLARES_METHOD** -> gui.server_events.modifiers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.modifiers.ShellPriceSet - **INHERITS** -> gui.server_events.modifiers._ShellPrice (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.EventStateModifier - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.EventStateModifier - **DECLARES_METHOD** -> gui.server_events.modifiers.EventStateModifier.getState (Runtime class dictionary)
- gui.server_events.modifiers._DT - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.server_events.modifiers._ShellPrice - **INHERITS** -> gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._ShellPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ShellPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._ShellPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ShellPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._ShellPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ShellPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceAll - **DECLARES_METHOD** -> gui.server_events.modifiers.C11nPriceGroupPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.MarathonEventModifier - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.modifiers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet - **INHERITS** -> gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceSet - **INHERITS** -> gui.server_events.modifiers._RentPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehRentPriceSet._getParamName (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehRentPriceSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehRentPriceSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet - **DECLARES_METHOD** -> gui.server_events.modifiers.VehRentPriceSet._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceAll - **INHERITS** -> gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPrice - **INHERITS** -> gui.server_events.modifiers._DiscountsListAction (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPrice - **INHERITS** -> gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPrice._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice - **DECLARES_METHOD** -> gui.server_events.modifiers._ItemsPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceSet - **INHERITS** -> gui.server_events.modifiers._C11nPrice (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceSet - **INHERITS** -> gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.modifiers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.modifiers.ReferralModifier - **INHERITS** -> gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceCond - **INHERITS** -> gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceCond - **INHERITS** -> gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceCond - **DECLARES_METHOD** -> gui.server_events.modifiers.VehPriceCond._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceCond - **DECLARES_METHOD** -> gui.server_events.modifiers.VehPriceCond._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceCond - **DECLARES_METHOD** -> gui.server_events.modifiers.VehPriceCond._getRequestCriteria (Runtime class dictionary)