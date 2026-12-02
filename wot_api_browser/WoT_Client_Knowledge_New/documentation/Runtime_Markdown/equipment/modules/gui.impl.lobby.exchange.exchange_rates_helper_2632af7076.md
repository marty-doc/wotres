# gui.impl.lobby.exchange.exchange_rates_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.exchange.exchange_rates_helper
- **Objects:** 143
- **Updated:** 2026-12-02 11:12:02

## Objects

### gui.impl.lobby.exchange.exchange_rates_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/exchange/exchange_rates_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "AccountSettings", 
    "Currency", 
    "DISCOUNT_ANIMATION_TIME", 
    "DiscountPresentation", 
    "EXCHANGE_GOLD_RATE_DISCOUNT_ANIMATION_SHOWED", 
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_NAME_TO_CURRENCIES", 
    "EXCHANGE_RATE_TO_UI_KEY", 
    "EXCHANGE_XP_RATE_DISCOUNT_ANIMATION_SHOWED", 
    "ExchangeDiscountType", 
    "ExchangeRate", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGuiLoader", 
    "IItemsCache", 
    "MAX_DISCOUNT_VALUE", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "NEED_ITEMS_TYPE_TO_EXCHANGE_RATE", 
    "R", 
    "SM_TYPE", 
    "_getDiscountUID", 
    "_isDiscountViewed", 
    "_setDiscountViewed", 
    "backport", 
    "calculateMaxPossibleFreeXp", 
    "convertGoldToGuiLimit", 
    "convertToGuiLimit", 
    "createSystemExchangeNotification", 
    "dependency", 
    "fillAllDiscountsModel", 
    "getAllLimitedDiscountsAmount", 
    "getCurrentTime", 
    "getExchangeRate", 
    "getRateNameFromCurrencies", 
    "getShowFormatRate", 
    "handleAndRoundStepperInput", 
    "handleUserValuesInput", 
    "isDiscountViewed", 
    "isExperienceTranslationRateDiscountViewed", 
    "isGoldExchangeRateDiscountViewed", 
    "makeI18nSuccess", 
    "setDiscountViewed", 
    "showAllPersonalDiscountsWindow", 
    "sortExchangeRatesDiscounts", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.DISCOUNT_ANIMATION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "exchangeRate", 
    "getExchangeRateType", 
    "getSelectedAmountOfDiscount", 
    "getWholeAmountOfDiscount", 
    "setSelectedAmountOfDiscount", 
    "setWholeAmountOfDiscount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getExchangeRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getSelectedAmountOfDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getWholeAmountOfDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setSelectedAmountOfDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setWholeAmountOfDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_GOLD_RATE_DISCOUNT_ANIMATION_SHOWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ExchangeGoldRateDiscountAnimationShowed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_RATE_FREE_XP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

experience_translation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_RATE_GOLD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold_exchange

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.EXCHANGE_XP_RATE_DISCOUNT_ANIMATION_SHOWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ExchangeXpRateDiscountAnimationShowed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExchangeRate(goldRateValue, resourceRateValue)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "goldRateValue", 
    "resourceRateValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeRate object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeRate object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "bestPersonalDiscount", 
    "commonServerDiscountRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "init", 
    "isDiscountAvailable", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRate", 
    "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.bestPersonalDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.commonServerDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.exchangeDiscountPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.isDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics

### gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Platform and System Integration

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache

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

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.MAX_SHOW_DISCOUNTS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.exchange.exchange_rates_helper._getDiscountUID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper._isDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper._setDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.calculateMaxPossibleFreeXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.convertGoldToGuiLimit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.convertToGuiLimit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount, amount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.createSystemExchangeNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldAmount, defaultRate, baseRate, isPersonalUnlimRate, exchangeType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.exchange.exchange_rates_helper.fillAllDiscountsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.getAllLimitedDiscountsAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (allDiscounts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.getCurrentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.getExchangeRate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.getRateNameFromCurrencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.getShowFormatRate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.handleAndRoundStepperInput

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### gui.impl.lobby.exchange.exchange_rates_helper.handleUserValuesInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### gui.impl.lobby.exchange.exchange_rates_helper.isDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discountType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.isExperienceTranslationRateDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.exchange.exchange_rates_helper.isGoldExchangeRateDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.setDiscountViewed

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.showAllPersonalDiscountsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeRateType, selectedValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.exchange_rates_helper.sortExchangeRatesDiscounts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discountsInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.exchange.exchange_rates_helper - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getSelectedAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setSelectedAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.getWholeAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.DiscountPresentation.setWholeAmountOfDiscount (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeDiscountType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._make (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._replace (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate._asdict (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.Currency - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.exchange_rates_helper.IGuiLoader.tutorial (Runtime property descriptor)