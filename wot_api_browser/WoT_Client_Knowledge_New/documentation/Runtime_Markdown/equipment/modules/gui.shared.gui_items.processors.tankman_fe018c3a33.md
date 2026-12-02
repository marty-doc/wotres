# gui.shared.gui_items.processors.tankman

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.tankman
- **Objects:** 192
- **Updated:** 2026-12-02 11:16:53

## Objects

### gui.shared.gui_items.processors.tankman

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/tankman.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "AutoReturnValidator", 
    "BaseBookConvertingFormatter", 
    "BigWorld", 
    "CURRENCY_TO_SM_TYPE", 
    "CrewSkinEquip", 
    "CrewSkinUnequip", 
    "CrewSkinsProcessorBase", 
    "Currency", 
    "GroupedRequestProcessor", 
    "IItemsCache", 
    "IRestoreController", 
    "ItemProcessor", 
    "Money", 
    "NO_SLOT", 
    "NotificationPriorityLevel", 
    "Processor", 
    "QuickServiceTankmanEquip", 
    "R", 
    "ResetAllTankmenSkills", 
    "SKILL_INDICES", 
    "SM_TYPE", 
    "SystemMessages", 
    "Tankman", 
    "TankmanAddSkill", 
    "TankmanAddSkills", 
    "TankmanAutoReturn", 
    "TankmanChangePassport", 
    "TankmanChangeRole", 
    "TankmanDismiss", 
    "TankmanDropSkills", 
    "TankmanEquip", 
    "TankmanFreeToOwnXpConvertor", 
    "TankmanRecruit", 
    "TankmanRecruitAndEquip", 
    "TankmanRestore", 
    "TankmanRetraining", 
    "TankmanReturn", 
    "TankmanTokenRecruit", 
    "TankmanUnload", 
    "TankmenJunkConverter", 
    "TransferTankmanXP", 
    "_getFinancialTransactionSysMsgType", 
    "_getRecruitPrice", 
    "_getSysMsgType", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPrice", 
    "formatPriceValue", 
    "getRoleUserName", 
    "getTankmanSkill", 
    "getTankmenRestoreInfo", 
    "logging", 
    "makeError", 
    "makeHtmlString", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeIntCompactDescrByID", 
    "makeSuccess", 
    "plugins", 
    "tankmen", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.AutoReturnValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "getCrewData"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.AutoReturnValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.AutoReturnValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### gui.shared.gui_items.processors.tankman.AutoReturnValidator.getCrewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.AutoReturnValidator"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseBookConvertingFormatter__crewBooks", 
    "getTextMessage", 
    "setCrewBooks", 
    "sortCrewBooks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.getTextMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.setCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewBooks, itemsCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.sortCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.CrewSkinEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.CrewSkinEquip._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinEquip"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.CrewSkinUnequip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.CrewSkinUnequip._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinUnequip"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.Currency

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.tankman.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Events and Handlers, User Interface

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeErrorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeSuccessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.IRestoreController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.ItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.ItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.ItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.tankman.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Vehicles

### gui.shared.gui_items.processors.tankman.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Vehicles

### gui.shared.gui_items.processors.tankman.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanEquip"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.R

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

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResetAllTankmenSkills__PREFIX", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanAddSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.TankmanAddSkill._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkill"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanAddSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanAddSkills__getSysMsgKey", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._TankmanAddSkills__getSysMsgKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.TankmanAddSkills._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAutoReturn"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanAutoReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanAutoReturn"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangePassport

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanChangePassport__hasUniqueData", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._TankmanChangePassport__hasUniqueData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tankman, firstNameID, lastNameID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanChangePassport._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangePassport"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangeRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanChangeRole._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanChangeRole"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDismiss

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "restore"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDismiss._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDismiss._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanDismiss._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDismiss"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDropSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanDropSkills__getTankmanSysMsgType", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._TankmanDropSkills__getTankmanSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dropSkillCostIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.tankman.TankmanDropSkills._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanDropSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanEquip._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanEquip._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruit._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruit._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanRecruit._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruit"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanRecruitAndEquip__getSysMsgPrefix", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRestore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRestore._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRestore"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.TankmanRestore._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRestore"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.tankman.TankmanRetraining

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TankmanRetraining__sysMessagePrefix", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRetraining._TankmanRetraining__sysMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanRetraining._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanRetraining._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanReturn._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanReturn.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanReturn"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanTokenRecruit"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanUnload

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TankmanUnload__sysMsgPrefix", 
    "_TankmanUnload__tmanQuantity", 
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__sysMsgPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__tmanQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanUnload._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmanUnload._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmanUnload"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TankmenJunkConverter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TankmenJunkConverter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TransferTankmanXP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor", 
    "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.tankman.TransferTankmanXP._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.tankman.TransferTankmanXP"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman._getFinancialTransactionSysMsgType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.tankman._getRecruitPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tmanCostTypeIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman._getSysMsgType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.formatPriceValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.getRoleUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.getTankmenRestoreInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### gui.shared.gui_items.processors.tankman.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.tankman.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

## Relationships

- gui.shared.gui_items.processors.tankman.TankmanRestore - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRestore - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRestore._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRestore - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRestore._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanReturn - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanReturn._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanReturn._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanReturn - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.TankmanReturn.vehicle (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.TankmanReturn - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanReturn._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDropSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDropSkills._TankmanDropSkills__getTankmanSysMsgType (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDropSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDropSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDropSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanTokenRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanTokenRecruit._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkill._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkill._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkill - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkill._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.CrewSkinEquip - **INHERITS** -> gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.CrewSkinEquip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.ItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanFreeToOwnXpConvertor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.TankmanRetraining - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRetraining._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRetraining._TankmanRetraining__sysMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRetraining._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.AutoReturnValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.AutoReturnValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.AutoReturnValidator.getCrewData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.AutoReturnValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.AutoReturnValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAddSkills._TankmanAddSkills__getSysMsgKey (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanEquip - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.tankman.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruit._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruit._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruit - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruit._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanEquip (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.QuickServiceTankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IRestoreController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP - **INHERITS** -> gui.shared.gui_items.Tankman.BaseBookConvertingFormatter (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TransferTankmanXP._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TransferTankmanXP._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TransferTankmanXP._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanAutoReturn - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangeRole - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanChangeRole - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanChangeRole._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmenJunkConverter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmenJunkConverter._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmenJunkConverter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.getTextMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.setCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.BaseBookConvertingFormatter.sortCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.CrewSkinUnequip - **INHERITS** -> gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinUnequip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.CrewSkinUnequip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.ResetAllTankmenSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.CrewSkinsProcessorBase._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanRecruitAndEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.tankman.TankmanUnload - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanUnload._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__sysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanUnload._TankmanUnload__tmanQuantity (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanUnload._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.tankman.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanChangePassport._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanChangePassport._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanChangePassport._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanChangePassport._TankmanChangePassport__hasUniqueData (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.tankman.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDismiss._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDismiss._request (Runtime class dictionary)
- gui.shared.gui_items.processors.tankman.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.processors.tankman.TankmanDismiss._errorHandler (Runtime class dictionary)