# open_bundle.gui.shared.gui_items.processors.processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.shared.gui_items.processors.processors
- **Objects:** 135
- **Updated:** 2026-12-02 11:22:21

## Objects

### open_bundle.gui.shared.gui_items.processors.processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/shared/gui_items/processors/processors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "GFNotificationTemplates", 
    "IAchievements20EarningController", 
    "IGuiLoader", 
    "IOpenBundleController", 
    "MessageConfirmator", 
    "Money", 
    "NotificationPriorityLevel", 
    "OpenBundleAchievesFormatter", 
    "ProcessNextStepProcessor", 
    "Processor", 
    "R", 
    "SystemMessages", 
    "TimeFormatter", 
    "ZERO_MONEY", 
    "_ProcessNextStepConfirmator", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getServerUTCTime", 
    "getTextResource", 
    "makeError", 
    "makeLocalServerTime", 
    "partial", 
    "plugins", 
    "pushGFNotification", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Currency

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Resources and Configuration

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Platform and System Integration, Crew and Skills, User Interface, Localization and Text

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Platform and System Integration

### open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader"
}

**Additional Topics:** User Interface, Platform and System Integration, Crew and Skills, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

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

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_processTankmanToken", 
    "_processTokens", 
    "formatData", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenName, tokenData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Vehicles

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ProcessNextStepProcessor__achievements", 
    "_ProcessNextStepProcessor__getCompensationValue", 
    "_ProcessNextStepProcessor__giuLoader", 
    "_ProcessNextStepProcessor__openBundle", 
    "_ProcessNextStepProcessor__preformatCompensationValue", 
    "_ProcessNextStepProcessor__pushCommonNotification", 
    "_ProcessNextStepProcessor__pushUnicNotification", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### open_bundle.gui.shared.gui_items.processors.processors.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### open_bundle.gui.shared.gui_items.processors.processors.R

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

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Resources and Configuration

### open_bundle.gui.shared.gui_items.processors.processors.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.pushGFNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.gui.shared.gui_items.processors.processors.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

## Relationships

- open_bundle.gui.shared.gui_items.processors.processors.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.pause (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IAchievements20EarningController.resume (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__preformatCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__getCompensationValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushCommonNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._ProcessNextStepProcessor__pushUnicNotification (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.ProcessNextStepProcessor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatData (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTankmanToken (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.OpenBundleAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._confirm (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors._ProcessNextStepConfirmator._gfMakeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.MessageConfirmator._makeMeta (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Currency - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyExternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Currency.currencyInternalName (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Currency - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Currency.convertExternal (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.gold (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getShortage (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.replace (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money._setValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.apply (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.eventCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.equipCoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.iterallitems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.hasMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.get (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.bpcoin (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.replaceAll (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.iteritems (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.crystal (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getPositive (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toAbs (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getCurrency (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.isDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.makeMoney (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.isCompound (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.extractMoneyDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money._Money__convert (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.isSet (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.currencies (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.exchange (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.makeFrom (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money._copy (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toNonNegative (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toDictsList (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toSignDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getSetCurrencies (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.Money.credits (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.items (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.toDict (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.Money.getSignValue (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.entitiesFactory (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.scale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.resourceManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.uiLogger (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.formatters (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.fini (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_METHOD** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.init (Runtime class dictionary)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.layoutManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.windowsManager (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.systemLocale (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader - **DECLARES_PROPERTY** -> open_bundle.gui.shared.gui_items.processors.processors.IGuiLoader.tutorial (Runtime property descriptor)
- open_bundle.gui.shared.gui_items.processors.processors - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.shared.gui_items.processors.processors - **IMPORTS** -> BigWorld (Runtime module namespace reference)