# gui.veh_post_progression.models.ext_money

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Progression and Economy
- **Identifier:** REPL://module/gui.veh_post_progression.models.ext_money
- **Objects:** 68
- **Updated:** 2026-12-02 11:17:45

## Objects

### gui.veh_post_progression.models.ext_money

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/models/ext_money.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "EXT_MONEY_UNDEFINED", 
    "EXT_MONEY_ZERO", 
    "EXT_MONEY_ZERO_CREDITS", 
    "ExtendedCurrency", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "GUI_ITEM_ECONOMY_CODE", 
    "Money", 
    "SoftException", 
    "_ALL_EXT", 
    "_FREE_XP", 
    "_VEH_XP", 
    "_XP", 
    "formatMoneyError", 
    "getFullXPFromXPPrice"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.CURRENCIES_CONSTANTS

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Currency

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.veh_post_progression.models.ext_money.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.EXT_MONEY_UNDEFINED

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.EXT_MONEY_ZERO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.EXT_MONEY_ZERO_CREDITS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedGuiItemEconomyCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE"
}

### gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE"
}

### gui.veh_post_progression.models.ext_money.Money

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_post_progression.models.ext_money.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.models.ext_money.Money"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.SoftException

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.veh_post_progression.models.ext_money._FREE_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money._VEH_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money._XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.formatMoneyError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.veh_post_progression.models.ext_money.getFullXPFromXPPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (balance, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.gold (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getShortage (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.replace (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money._setValue (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.apply (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.eventCoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.equipCoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.iterallitems (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getNegative (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.hasMoney (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.get (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.bpcoin (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.replaceAll (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.iteritems (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.copy (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.crystal (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getPositive (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toAbs (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getCurrency (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.isDefined (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.makeMoney (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.isCompound (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.extractMoneyDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money._Money__convert (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.isSet (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.currencies (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.exchange (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.makeFrom (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.isCurrencyDefined (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money._copy (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toNonNegative (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toDictsList (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toSignDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getSetCurrencies (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.Money.credits (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.items (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.toDict (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Money - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Money.getSignValue (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.models.ext_money.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.ext_money.ExtendedCurrency - **INHERITS** -> gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.Currency - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Currency.currencyExternalName (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Currency - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Currency.currencyInternalName (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.Currency - **DECLARES_METHOD** -> gui.veh_post_progression.models.ext_money.Currency.convertExternal (Runtime class dictionary)
- gui.veh_post_progression.models.ext_money.ExtendedGuiItemEconomyCode - **INHERITS** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.ext_money - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.veh_post_progression.models.ext_money.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.veh_post_progression.models.ext_money.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)