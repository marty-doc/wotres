# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying
- **Objects:** 76
- **Updated:** 2026-12-02 11:02:32

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/style_buying.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Currency", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "ExchangeCreditsWebProductMeta", 
    "I18nConfirmDialogMeta", 
    "IItemsCache", 
    "Money", 
    "SoftException", 
    "StyleBuyingProcessor", 
    "_buyRequestConfirmation", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "dyn_utils", 
    "formatPrice", 
    "showBuyGoldForBundle", 
    "showBuyProductOverlay", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.DIALOG_BUTTON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getItemIconType", 
    "_getSubmitterType", 
    "getEventType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getItemIconType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.I18nConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.SoftException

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StyleBuyingProcessor__buy", 
    "_StyleBuyingProcessor__itemsCache", 
    "_StyleBuyingProcessor__obtainByDynamicCurrency", 
    "_StyleBuyingProcessor__obtainByOrdinaryCurrency", 
    "buy", 
    "mayObtain", 
    "setBuyParams", 
    "setConfiramtionKey", 
    "setStyle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.mayObtain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setBuyParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setConfiramtionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmationKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying._buyRequestConfirmation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (productName, priceStr, key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.showBuyGoldForBundle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.showBuyProductOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.mayObtain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.StyleBuyingProcessor.setConfiramtionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.ExchangeCreditsWebProductMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.style_buying.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)