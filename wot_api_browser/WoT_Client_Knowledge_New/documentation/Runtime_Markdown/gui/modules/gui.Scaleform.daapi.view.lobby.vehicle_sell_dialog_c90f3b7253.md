# gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:37

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_sell_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "AccountSettings", 
    "CACHE_SYNC_REASON", 
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "CustomizationType", 
    "FITTING_TYPES", 
    "GOODIE_VARIETY", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestoreController", 
    "ITEM_TYPES", 
    "IWotPlusController", 
    "ItemTags", 
    "MONEY_UNDEFINED", 
    "R", 
    "REQ_CRITERIA", 
    "SeasonType", 
    "SystemMessages", 
    "TYPES_ORDER", 
    "TankSetupGroupsId", 
    "VehicleSellDialog", 
    "VehicleSellDialogMeta", 
    "VehicleSeller", 
    "_BARRACKS_DROP_DOWN_DATA_PROVIDER", 
    "_BoosterData", 
    "_CustomizationData", 
    "_DEMOUNT_KIT_ONE", 
    "_DK_CURRENCY", 
    "_INVENTORY_SHELLS", 
    "_ModulesData", 
    "_OptionalDeviceData", 
    "_SETTINGS_KEY", 
    "_SETTINGS_OPEN_ENTRY", 
    "_ShellData", 
    "_VSDItemData", 
    "_VSDMoney", 
    "_WOT_PLUS_ONE", 
    "_WP_CURRENCY", 
    "_findCurrency", 
    "_getCurrencyIterator", 
    "_getDialogSettings", 
    "_getSlidingComponentOpened", 
    "_setSlidingComponentOpened", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "event_dispatcher", 
    "formatDeletedTankmanStr", 
    "g_clientUpdateManager", 
    "getCustomizationItemSellCountForVehicle", 
    "getDemountKitForOptDevice", 
    "getRoleTextWithLabel", 
    "int2roman", 
    "isDemountKitApplicableTo", 
    "iterVehTypeCDsInNationGroup", 
    "makeHtmlString", 
    "makeTooltip", 
    "packActionTooltipData", 
    "packItemActionTooltipData", 
    "plugins", 
    "showBuyGoldForEquipment", 
    "text_styles", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ACTION_TOOLTIPS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CURRENCIES_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.FITTING_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ITEM_TYPES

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ItemTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "_VehicleSellDialog__accountMoney", 
    "_VehicleSellDialog__addVSDItem", 
    "_VehicleSellDialog__c11nService", 
    "_VehicleSellDialog__controlNumber", 
    "_VehicleSellDialog__doSellVehicle", 
    "_VehicleSellDialog__enteredControlNumber", 
    "_VehicleSellDialog__getControlQuestion", 
    "_VehicleSellDialog__getCrewData", 
    "_VehicleSellDialog__getIsDemountKitEnabled", 
    "_VehicleSellDialog__getNationGroupVehicles", 
    "_VehicleSellDialog__getOtherVehiclesShells", 
    "_VehicleSellDialog__getSellVehicleData", 
    "_VehicleSellDialog__goodiesCache", 
    "_VehicleSellDialog__income", 
    "_VehicleSellDialog__isCrewDismissal", 
    "_VehicleSellDialog__isDemountKitEnabled", 
    "_VehicleSellDialog__items", 
    "_VehicleSellDialog__itemsCache", 
    "_VehicleSellDialog__nationGroupVehicles", 
    "_VehicleSellDialog__onSellLimitUpdate", 
    "_VehicleSellDialog__onSetCrystalHandler", 
    "_VehicleSellDialog__onSetEquipCoinHandler", 
    "_VehicleSellDialog__onSetGoldHandler", 
    "_VehicleSellDialog__onSetGoodiesHandler", 
    "_VehicleSellDialog__otherVehicleShells", 
    "_VehicleSellDialog__prepareInventoryModules", 
    "_VehicleSellDialog__prepareInventoryShells", 
    "_VehicleSellDialog__prepareOnVehicleShells", 
    "_VehicleSellDialog__prepareVehicleBoosters", 
    "_VehicleSellDialog__prepareVehicleCustomizations", 
    "_VehicleSellDialog__prepareVehicleEquipments", 
    "_VehicleSellDialog__prepareVehicleOptionalDevices", 
    "_VehicleSellDialog__restore", 
    "_VehicleSellDialog__sendControlQuestion", 
    "_VehicleSellDialog__shopResyncHandler", 
    "_VehicleSellDialog__subscribe", 
    "_VehicleSellDialog__unsubscribe", 
    "_VehicleSellDialog__updateMoney", 
    "_VehicleSellDialog__updateSubmitButton", 
    "_VehicleSellDialog__updateTotalCost", 
    "_VehicleSellDialog__useCtrlQuestion", 
    "_VehicleSellDialog__vehInvID", 
    "_VehicleSellDialog__vehicle", 
    "_VehicleSellDialog__vehicleSellPrice", 
    "_VehicleSellDialog__wotPlus", 
    "_dispose", 
    "_populate", 
    "onSelectionChanged", 
    "onWindowClose", 
    "sell", 
    "setCrewDismissal", 
    "setDialogSettings", 
    "setUserInput"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__addVSDItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__doSellVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getControlQuestion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getCrewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getIsDemountKitEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getNationGroupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getOtherVehiclesShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getSellVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSellLimitUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetCrystalHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crystals)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetEquipCoinHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipCoin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoldHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoodiesHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareOnVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, currentBalance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__sendControlQuestion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__shopResyncHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateSubmitButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateTotalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__useCtrlQuestion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onSelectionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, toInventory, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setCrewDismissal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setDialogSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setUserInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableButtonS", 
    "as_setControlQuestionDataS", 
    "as_setDataS", 
    "as_setSellEnabledS", 
    "as_setTotalS", 
    "as_updateAccountMoneyS", 
    "as_visibleControlBlockS", 
    "onSelectionChanged", 
    "sell", 
    "setCrewDismissal", 
    "setDialogSettings", 
    "setUserInput"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_enableButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setControlQuestionDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isGold, value, question)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setSellEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setTotalS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, common, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_updateAccountMoneyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_visibleControlBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.onSelectionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, toInventory, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setCrewDismissal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setDialogSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setUserInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleSeller__accumulatePrice", 
    "_VehicleSeller__formatPrice", 
    "_VehicleSeller__getGainSpendMoney", 
    "_VehicleSeller__hasPairModification", 
    "_VehicleSeller__lobbyContext", 
    "_VehicleSeller__restore", 
    "_VehicleSeller__splitDataByVehicle", 
    "_VehicleSeller__splitInventory", 
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "boosters", 
    "customizationItems", 
    "eqs", 
    "gainMoney", 
    "getCurrencyString", 
    "inventory", 
    "isCrewDismiss", 
    "isDismantlingForMoney", 
    "isRemovedAfterRent", 
    "itemsForDemountKit", 
    "itemsFreeToDemount", 
    "nationGroupVehs", 
    "optDevs", 
    "shells", 
    "spendMoney", 
    "usedDemountKitsCount", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__accumulatePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__formatPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__getGainSpendMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVehicle, vehicles, vehShells, vehEqs, boosters, optDevicesToSell, inventory, customizationItems, itemsForDemountKit, itemsForFreeDemount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller.getCurrencyString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._BoosterData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._CustomizationData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._DEMOUNT_KIT_ONE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._DK_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

demountKit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._INVENTORY_SHELLS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

inventoryShells

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ModulesData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptionalDeviceData__getAlertIconTooltip", 
    "_OptionalDeviceData__itemsCache", 
    "_OptionalDeviceData__lobbyContext", 
    "_OptionalDeviceData__wotPlus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData._OptionalDeviceData__getAlertIconTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, optDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleSellDialog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._SETTINGS_OPEN_ENTRY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isOpened

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ShellData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VSDItemData__fittingItem", 
    "_VSDItemData__itemType", 
    "_flashData", 
    "_itemRemovalPrice", 
    "_itemSellPrice", 
    "guiItem", 
    "isRemovableForMoney", 
    "itemRemovalPrice", 
    "itemSellPrice", 
    "itemType", 
    "removeCurrency", 
    "setItemID", 
    "toFlashVO", 
    "toInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.guiItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.isRemovableForMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemRemovalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemSellPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.removeCurrency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.setItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toFlashVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "extract", 
    "getShortage", 
    "isEmpty", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.extract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, have)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._WOT_PLUS_ONE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._WP_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wotPlusVSD

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._findCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (have, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getCurrencyIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getDialogSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._getSlidingComponentOpened

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._setSlidingComponentOpened

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.formatDeletedTankmanStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getCustomizationItemSellCountForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getDemountKitForOptDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.getRoleTextWithLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.isDemountKitApplicableTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.packActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.packItemActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.showBuyGoldForEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._BoosterData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._CustomizationData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ModulesData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toInventory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.guiItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.setItemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemRemovalPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.isRemovableForMoney (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.toFlashVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.itemSellPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData.removeCurrency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getOtherVehiclesShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getControlQuestion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__sendControlQuestion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetEquipCoinHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getCrewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateTotalCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateSubmitButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareOnVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setCrewDismissal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__shopResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.onSelectionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__updateMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareInventoryShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleCustomizations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setUserInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__useCtrlQuestion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog.setDialogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__addVSDItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoodiesHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getSellVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getIsDemountKitEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__prepareVehicleOptionalDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetCrystalHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSetGoldHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__doSellVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__getNationGroupVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__onSellLimitUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialog._VehicleSellDialog__unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._OptionalDeviceData._OptionalDeviceData__getAlertIconTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._ShellData - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDItemData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog._VSDMoney.extract (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getTier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ItemTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setControlQuestionDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setTotalS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setUserInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setDialogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_visibleControlBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_enableButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.onSelectionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_updateAccountMoneyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.as_setSellEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSellDialogMeta.setCrewDismissal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__getGainSpendMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__splitInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__accumulatePrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller._VehicleSeller__formatPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.VehicleSeller.getCurrencyString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)