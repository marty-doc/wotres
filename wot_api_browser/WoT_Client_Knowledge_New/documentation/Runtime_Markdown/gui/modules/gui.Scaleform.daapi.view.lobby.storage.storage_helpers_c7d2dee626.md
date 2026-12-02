# gui.Scaleform.daapi.view.lobby.storage.storage_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.storage_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:08

## Objects

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/storage_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 94, 
  "attribute_names": [
    "AccountSettings", 
    "BUTTON_LINKAGES", 
    "CATEGORIES_COUNT", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "Currency", 
    "Customization", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITEM_PRICE_EMPTY", 
    "KPI", 
    "LAST_STORAGE_VISITED_TIMESTAMP", 
    "MENU", 
    "OPT_DEVICE_CATEGORIES_ORDER", 
    "OptDeviceBonusesDescriptionBuilder", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RES_SHOP", 
    "STORAGE", 
    "STORAGE_CONSTANTS", 
    "STORE_CONSTANTS", 
    "SlotCategories", 
    "SoftException", 
    "Vehicle", 
    "_CUSTOMIZATION_VEHICLE_CRITERIA", 
    "_HANDLERS_MAP", 
    "_MAX_COMPATIBLE_GUNS_COUNT", 
    "_MAX_COMPATIBLE_VEHS_COUNT", 
    "_MENU", 
    "_calculateVehicleMaxAdditionalPrice", 
    "_generateDescr", 
    "_getActionBtnTooltipForOptDevice", 
    "_getContextMenuHandlerID", 
    "_getVehicleDescription", 
    "_getVehicleInfo", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "chain", 
    "createStorageDefVO", 
    "customizationPreview", 
    "dependency", 
    "division", 
    "dummyFormatter", 
    "enoughCreditsForRestore", 
    "g_htmlTemplates", 
    "getAvailableForSellCustomizationCount", 
    "getCategoriesIcons", 
    "getCurrentTimestamp", 
    "getItemExtraParams", 
    "getItemPricesVO", 
    "getItemVo", 
    "getKpiValueString", 
    "getMoneyVO", 
    "getShopVehicleIconPath", 
    "getStorageItemDescr", 
    "getStorageItemIcon", 
    "getStorageItemName", 
    "getStorageShellsCriteria", 
    "getStorageShellsData", 
    "getStorageVehicleVo", 
    "getTopVehicleByNation", 
    "getTypeUserName", 
    "getVehicleCDForStyle", 
    "getVehicleName", 
    "getVehicleRestoreInfo", 
    "getVehicleStateIcon", 
    "i18n", 
    "icons", 
    "int2roman", 
    "isCustomizationAvailableForSell", 
    "isStorageSessionTimeout", 
    "logging", 
    "makeTooltip", 
    "makeVehicleTypeCompDescrByName", 
    "nations", 
    "params_helper", 
    "random", 
    "showStylePreview", 
    "showStyleProgressionPreview", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.BUTTON_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.CATEGORIES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.LAST_STORAGE_VISITED_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastStorageVisitedTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "KPI_HTML_TEMPLATE", 
    "KPI_VALUE_TEMPLATE", 
    "_OptDeviceBonusesDescriptionBuilder__createEffectString", 
    "_OptDeviceBonusesDescriptionBuilder__createKpiString", 
    "_OptDeviceBonusesDescriptionBuilder__kpiFormat", 
    "getDescription", 
    "getDescriptionByKpiStrings", 
    "getEffectDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__createEffectString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__createKpiString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpi)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__kpiFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpi, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getDescriptionByKpiStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getEffectDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4028, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_600X450_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_600X450_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_600X450_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_600X450_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_ALL_ENUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_ALL_ENUM", 
    "MAPS_SHOP_CURRENCY_180X135_BON", 
    "MAPS_SHOP_CURRENCY_180X135_CREDITS", 
    "MAPS_SHOP_CURRENCY_180X135_FREEXP", 
    "MAPS_SHOP_CURRENCY_180X135_GOLD", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_CAMO", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_STYLE", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_ALL_ENUM", 
    "MAPS_SHOP_KPI_BONS_BENEFITS", 
    "MAPS_SHOP_KPI_CROW_BENEFITS", 
    "MAPS_SHOP_KPI_FREEXP_RESERVE", 
    "MAPS_SHOP_KPI_INFINITY_BENEFITS", 
    "MAPS_SHOP_KPI_MONEY_BENEFITS", 
    "MAPS_SHOP_KPI_STAR_ICON_BENEFITS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_180X135_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_180X135_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_360X270_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_360X270_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_600X450_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_600X450_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_ALL_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_CHINA", 
    "MAPS_SHOP_NATIONS_FLAG_CZECH", 
    "MAPS_SHOP_NATIONS_FLAG_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_FRANCE", 
    "MAPS_SHOP_NATIONS_FLAG_GERMANY", 
    "MAPS_SHOP_NATIONS_FLAG_ITALY", 
    "MAPS_SHOP_NATIONS_FLAG_JAPAN", 
    "MAPS_SHOP_NATIONS_FLAG_POLAND", 
    "MAPS_SHOP_NATIONS_FLAG_SWEDEN", 
    "MAPS_SHOP_NATIONS_FLAG_UK", 
    "MAPS_SHOP_NATIONS_FLAG_USA", 
    "MAPS_SHOP_NATIONS_FLAG_USSR", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_1", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_14", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_180", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_2", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_3", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_30", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_360", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_7", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_90", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_WOT", 
    "MAPS_SHOP_REWARDS_48X48_ADDITIONALBRIEFING", 
    "MAPS_SHOP_REWARDS_48X48_COMBATPAYMENTS", 
    "MAPS_SHOP_REWARDS_48X48_CREW", 
    "MAPS_SHOP_REWARDS_48X48_EFFECT_ICON", 
    "MAPS_SHOP_REWARDS_48X48_EQUIPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_EXP", 
    "MAPS_SHOP_REWARDS_48X48_FREEEXP", 
    "MAPS_SHOP_REWARDS_48X48_FRONTLINE_COUPON", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_14DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_180DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_1DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_2DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_30DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_360DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_3DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_7DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_90DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANK", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANKRENT", 
    "MAPS_SHOP_REWARDS_48X48_MILITARYEXERCISES", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BONDS", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_EVENT_COIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_GOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getArtefactIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getBoosterIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getModuleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORAGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "BLUEPRINTS_BUTTONLABEL_GOTOBLUEPRINTS", 
    "BLUEPRINTS_CARD_ADDITIONAL", 
    "BLUEPRINTS_CARD_CONVERTAVAILABLE", 
    "BLUEPRINTS_CARD_CONVERTREQUIRED", 
    "BLUEPRINTS_CARD_PLUS", 
    "BLUEPRINTS_CAROUSEL_TITLE", 
    "BLUEPRINTS_CHECKBOX_LABEL", 
    "BLUEPRINTS_NATIONBAR_TITLE", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_BODY", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_HEADER", 
    "BLUEPRINTS_NOITEMS_FILL_BODY", 
    "BLUEPRINTS_NOITEMS_FILL_HEADER", 
    "BLUEPRINTS_NOITEMS_RECEIVE_BODY", 
    "BLUEPRINTS_NOITEMS_RECEIVE_HEADER", 
    "BLUEPRINTS_TITLE", 
    "BUTTONDECONSTRUCT_TOOLTIP_BODY", 
    "BUTTONDECONSTRUCT_TOOLTIP_HEADER", 
    "BUTTONLABEL_ACTIVATE", 
    "BUTTONLABEL_PREVIEW", 
    "BUTTONLABEL_REMOVE", 
    "BUTTONLABEL_RESTORE", 
    "BUTTONLABEL_SELECT", 
    "BUTTONLABEL_SELL", 
    "BUTTONSELL_TOOLTIP_BODY", 
    "BUTTONSELL_TOOLTIP_HEADER", 
    "BUTTONUPGRADE_TOOLTIP_BODY", 
    "CARD_ATTACHMENT_HOVER_PARTOFBUNDLE_LABEL", 
    "CARD_CANNOTSELLTITLE", 
    "CARD_VEHICLE_HOVER_MAXADDITIONALPRICELABEL", 
    "CARD_VEHICLE_HOVER_RESTOREAVAILABLELABEL", 
    "CARD_VEHICLE_TRADEOFFPRICELABEL", 
    "CREWBOOKS_FILTERS_NATION", 
    "CREWBOOKS_FILTERS_NATION_ALL", 
    "CREWBOOKS_FILTERS_TITLE", 
    "CREWBOOKS_NOITEMS_INFO", 
    "CUSTOMIZATIONSUITABLEFORALL_LABEL", 
    "CUSTOMIZATIONSUITABLE_LABEL", 
    "CUSTOMIZATION_NOITEMS_NAVIGATIONBUTTON", 
    "CUSTOMIZATION_NOITEMS_TITLE", 
    "CUSTOMIZATION_SECTIONTITLE", 
    "DEVICES_FILTERS_ALL", 
    "DEVICES_FILTERS_DELUXE", 
    "DEVICES_FILTERS_MODERNIZED", 
    "DEVICES_FILTERS_SIMPLE", 
    "DEVICES_FILTERS_TROPHY", 
    "EQUIPMENT_COOLDOWN", 
    "EQUIPMENT_EXTENDEDDESCRIPTION", 
    "FILTER_NORESULTSBTN_LABEL", 
    "FILTER_SOMETIERSONLYMESSAGE", 
    "FILTER_WARNINGMESSAGE", 
    "FORSELL_NOITEMS_TITLE", 
    "FORSELL_SECTIONTITLE", 
    "INHANGAR_FILTERTITLE", 
    "INHANGAR_NOIMAGE", 
    "INHANGAR_NOITEMS_ALLTAB_TITLE", 
    "INHANGAR_NOITEMS_RENTTAB_TITLE", 
    "INHANGAR_NOITEMS_RESTORETAB_TITLE", 
    "INHANGAR_SECTIONTITLE", 
    "INHANGAR_TABS_ALL", 
    "INHANGAR_TABS_RENT", 
    "INHANGAR_TABS_RESTORE", 
    "INVENTORY_FILTERTYPE_CONSUMABLES", 
    "INVENTORY_FILTERTYPE_INSTRUCTIONS", 
    "INVENTORY_FILTERTYPE_OTHER", 
    "MARKEVERYTHING", 
    "MODULECOMPATIBLE_LABEL", 
    "MODULECOMPATIBLE_MOREVEHICLES", 
    "NOTAVAILABLE_NAVIGATIONBUTTON", 
    "NOTAVAILABLE_TITLE", 
    "OFFERS_EXPIRATION", 
    "OFFERS_GIFTAMOUNT", 
    "OFFERS_GIFTSTITLE", 
    "OFFERS_NOITEMS_TITLE", 
    "OFFERS_SECTIONTITLE", 
    "OPTDEVICE_HOVER_EFFECT", 
    "PERSONALRESERVES_ACTIVECOUNTLABEL", 
    "PERSONALRESERVES_CARD_ACTIVATED", 
    "PERSONALRESERVES_CARD_NOTAVAILABLE", 
    "PERSONALRESERVES_DURATIONFILTER_BTN_LABEL", 
    "PERSONALRESERVES_DURATIONFILTER_LABEL", 
    "PERSONALRESERVES_FILTERTITLE", 
    "PERSONALRESERVES_NAVIGATETOSHOPLABEL", 
    "PERSONALRESERVES_NOITEMS_TITLE", 
    "PERSONALRESERVES_SECTIONTITLE", 
    "PERSONALRESERVES_TYPEFILTER_LABEL", 
    "RESTORETIMELEFT_TIMELESS", 
    "SHELLCOMPATIBLE_LABEL", 
    "SHELLCOMPATIBLE_MOREGUNS", 
    "STORAGE_BALANCELABEL", 
    "STORAGE_FILTERTITLE", 
    "STORAGE_NOITEMS_NAVIGATIONBUTTON", 
    "STORAGE_NOITEMS_TITLE", 
    "STORAGE_NOITEMS_TITLESHORT", 
    "STORAGE_SECTIONTITLE", 
    "STORAGE_TABS_ALL", 
    "STORAGE_TABS_CONSUMABLE", 
    "STORAGE_TABS_CREWBOOKS", 
    "STORAGE_TABS_DEVICES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_EQUIPMENT", 
    "STORAGE_TABS_MODULES", 
    "STORAGE_TABS_MODULES_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_MODULES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_SHELLS", 
    "STORAGE_TABS_SHELLS_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_SHELLS_FILTER_TYPE_LABEL", 
    "STORAGE_VEHICLESELECTPOPOVER_LABEL", 
    "STYLEPREVIEW_TOOLTIP", 
    "VEHICLESELECTPOPOVER_NOVEHICLES", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "VEHICLESELECTPOPOVER_VEHICLENAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MAX_COMPATIBLE_VEHS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._calculateVehicleMaxAdditionalPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._getActionBtnTooltipForOptDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._getContextMenuHandlerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._getVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers._logger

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

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain"
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.createStorageDefVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.customizationPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.dummyFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.enoughCreditsForRestore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (restoreCreditsPrice, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getAvailableForSellCustomizationCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getItemVo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getKpiValueString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getMoneyVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (moneyObj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getShopVehicleIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getStorageItemDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getStorageItemIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getStorageShellsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsCache, invVehicles, compatible)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getStorageShellsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getStorageVehicleVo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getVehicleCDForStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getVehicleName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.getVehicleStateIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.isStorageSessionTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.showStyleProgressionPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, descr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.storage_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain.from_iterable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.chain.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORAGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.BUTTON_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getModuleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.hasShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.RES_SHOP.getStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> random (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getEffectDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__createEffectString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__kpiFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder._OptDeviceBonusesDescriptionBuilder__createKpiString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.OptDeviceBonusesDescriptionBuilder.getDescriptionByKpiStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.vehicleTypes (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.value (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.specValue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.isDebuff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.isPositive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.situational (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.getDescriptionR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.Type (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.KPI.Name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.HtmlTemplatesCache (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers._MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.boundInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.requiredToken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.userTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization._getQuestsForToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.buyCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isRare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.mayInstall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getBoundVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isQuestsProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.hasBattleEffect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isSummer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.texture (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getIconApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.inventoryCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.mayApply (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getSpecialArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isWinter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.showDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isQuestInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.fullCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isStyleOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isDim (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isAllSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.specialEventName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.userType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isProgressive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.rarity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.fullInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isHiddenInUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.groupID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isNew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.specialEventIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.specialEventTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.itemFullTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.iconUrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isWide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isVehicleBound (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.priceGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization._matchVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.installedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isLimited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.customizationDisplayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.progressionConditions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.priceGroupTags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.bonus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isDesert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.seasons (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.isEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.groupUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)