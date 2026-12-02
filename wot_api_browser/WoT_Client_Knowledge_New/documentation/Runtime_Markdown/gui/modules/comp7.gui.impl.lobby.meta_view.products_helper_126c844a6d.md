# comp7.gui.impl.lobby.meta_view.products_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.products_helper
- **Objects:** 193
- **Updated:** 2026-12-02 10:58:20

## Objects

### comp7.gui.impl.lobby.meta_view.products_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/products_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AccountSettings", 
    "BaseProductModel", 
    "COMP7_SHOP_SEEN_PRODUCTS", 
    "COMP7_UI_SECTION", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ItemsBonus", 
    "LOG_WARNING", 
    "ProductState", 
    "ProductTypes", 
    "RewardProductModel", 
    "Style3dProductModel", 
    "TOOLTIPS_CONSTANTS", 
    "VehicleProductModel", 
    "_COMP7_PREV_SEASON_PRODUCTS", 
    "_PRODUCT_TYPE_ORDER", 
    "_PRODUCT_TYPE_TO_MODEL", 
    "_getProductState", 
    "_getProductTypeData", 
    "_setGenericData", 
    "_setRewardSpecificData", 
    "_setSpecificData", 
    "_setStyleSpecificData", 
    "_setVehicleSpecificData", 
    "absolute_import", 
    "addSeenProduct", 
    "dependency", 
    "fillVehicleModel", 
    "g_cache", 
    "getCDFromId", 
    "getComp7BonusPacker", 
    "getItemType", 
    "getSeenProducts", 
    "getStylePreviewVehicle", 
    "getVehicleCDAndStyle", 
    "hasUnseenProduct", 
    "packProduct", 
    "setProductModelData", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getId", 
    "getIsNew", 
    "getLimitedQuantity", 
    "getPriceType", 
    "getRank", 
    "getState", 
    "getTooltipId", 
    "getType", 
    "price", 
    "setDescription", 
    "setId", 
    "setIsNew", 
    "setLimitedQuantity", 
    "setRank", 
    "setState", 
    "setTooltipId", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getLimitedQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setLimitedQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.COMP7_SHOP_SEEN_PRODUCTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7ShopSeenProducts

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.products_helper.COMP7_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### comp7.gui.impl.lobby.meta_view.products_helper.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ProductState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "INPROGRESS", 
    "LOCKED", 
    "PURCHASED", 
    "READYTOPURCHASE", 
    "READYTORESTORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ProductState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ProductState"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BASE", 
    "REWARD", 
    "STYLE3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getRewardType", 
    "reward"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel.getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel.reward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCanGoToCustomization", 
    "getName", 
    "getVehicleInfoType", 
    "setCanGoToCustomization", 
    "setName", 
    "vehicleInfo"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getCanGoToCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.setCanGoToCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.products_helper.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCanGoToHangar", 
    "getVehicleInfoType", 
    "setCanGoToHangar", 
    "vehicleInfo"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.getCanGoToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.setCanGoToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._getProductState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._getProductTypeData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (product)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._setGenericData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._setRewardSpecificData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._setSpecificData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, productCD, productType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._setStyleSpecificData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper._setVehicleSpecificData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.addSeenProduct

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (product)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.getCDFromId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemType, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.getComp7BonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.getItemType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.getSeenProducts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.getStylePreviewVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.getVehicleCDAndStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Store and Purchases, Vehicles

### comp7.gui.impl.lobby.meta_view.products_helper.hasUnseenProduct

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (products)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.packProduct

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (productData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.setProductModelData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (productData, productModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.gui.impl.lobby.meta_view.products_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel.reward (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.RewardProductModel.getRewardType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.format (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getList (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.hasIconFormat (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.items (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getCanGoToCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.setName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.setCanGoToCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.getVehicleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.Style3dProductModel.vehicleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setLimitedQuantity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.price (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getPriceType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getIsNew (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getLimitedQuantity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setTooltipId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.BaseProductModel.setIsNew (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ProductTypes._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.base_product_model.BaseProductModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.setCanGoToHangar (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.getVehicleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.getCanGoToHangar (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.VehicleProductModel.vehicleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.ProductState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.ProductState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ProductState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.products_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.buyItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setDOFenabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.createCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.destroyCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCamouflages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.resetHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.closeCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getStyles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.showCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getPaints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.selectRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.stopHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isOver3dScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getHightlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.startHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getSelectionMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.setDOFparams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemByID (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.isRegionSelected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.highlightRegions (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.getItemByCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.ICustomizationService.sellItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.products_helper.AccountSettings.setSessionSettings (Runtime class dictionary)