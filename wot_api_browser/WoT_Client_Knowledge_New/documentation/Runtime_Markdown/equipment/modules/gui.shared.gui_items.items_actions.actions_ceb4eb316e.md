# gui.shared.gui_items.items_actions.actions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.items_actions.actions
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:46

## Objects

### gui.shared.gui_items.items_actions.actions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/items_actions/actions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "AccountSettings", 
    "ActivateBoosterAction", 
    "AmmunitionBuyAndInstall", 
    "AsyncGUIItemAction", 
    "AutoFillVehicleLayoutProcessor", 
    "BUY_AND_ACTIVATE_TIMEOUT", 
    "BoosterActivator", 
    "BoosterBuyer", 
    "BuyAction", 
    "BuyAndActivateBooster", 
    "BuyAndExchangeStateEnum", 
    "BuyAndInstallBattleBoosters", 
    "BuyAndInstallBattleBoostersProcessor", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallConsumablesProcessor", 
    "BuyAndInstallItemAction", 
    "BuyAndInstallItemProcessor", 
    "BuyAndInstallOptDevices", 
    "BuyAndInstallShells", 
    "BuyAndInstallShellsProcessor", 
    "BuyAndInstallWithOptionalSellItemAction", 
    "BuyBattleAbilities", 
    "BuyBattleAbilitiesProcessor", 
    "BuyBerthsAction", 
    "BuyBoosterAction", 
    "BuyModuleMeta", 
    "BuyVehicleSlotAction", 
    "CachedItemAction", 
    "Callable", 
    "ChangeSetupEquipmentsIndex", 
    "ChangeVehicleNationAction", 
    "ChangeVehicleSetupEquipments", 
    "ConvertBlueprintFragmentAction", 
    "ConvertBlueprintFragmentProcessor", 
    "ConvertJunkTankmenAction", 
    "Currency", 
    "DeconstructMultOptDevice", 
    "DeconstructOptDevice", 
    "DialogsInterface", 
    "DiscardPairsProcessor", 
    "DiscardPostProgressionPairs", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXT_MONEY_ZERO", 
    "EquippedModernizedDeviceDestroyProcessor", 
    "ExchangeCreditsForSlotMeta", 
    "ExchangeCreditsSingleItemMeta", 
    "ExchangeXpMeta", 
    "FillAllTankmenSkillsAction", 
    "FillingAllUntrainedPerksProcessor", 
    "FrontlineInstallReserves", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GroupedItemAction", 
    "IExchangeRatesWithDiscountsProvider", 
    "IGUIItemAction", 
    "IGoodiesCache", 
    "IGuiLoader", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "ITradeInController", 
    "IWotPlusController", 
    "InstallBattleAbilities", 
    "InstallBattleAbilitiesProcessor", 
    "InstallItemAction", 
    "ItemDeconstructSpec", 
    "ItemDeconstructionProcessorMessage", 
    "ItemSellSpec", 
    "LOG_ERROR", 
    "LocalSellModuleMeta", 
    "MAX_ITEMS_FOR_OPERATION", 
    "ModuleBuyAction", 
    "ModuleDeconstruct", 
    "ModuleSeller", 
    "ModuleUpgradeProcessor", 
    "Money", 
    "MultItemsDeconstructionProcessorMessage", 
    "MultipleModulesSeller", 
    "NATION_CHANGE_VIEWED", 
    "NO_TANKMAN", 
    "OptDeviceInstaller", 
    "OptDevicesInstaller", 
    "PREMIUM_BOOSTER_IDS", 
    "PurchasePairProcessor", 
    "PurchasePostProgressionPair", 
    "PurchasePostProgressionSteps", 
    "PurchaseStepsProcessor", 
    "PurchaseVehSkillTreeSteps", 
    "PurchaseVehSkillTreeStepsProcessor", 
    "QuickServiceTankmanEquip", 
    "QuickServiceTankmanEquipAction", 
    "R", 
    "REQ_CRITERIA", 
    "RemoveOptionalDevice", 
    "RequestCriteria", 
    "RequestState", 
    "ResetAllTankmenSkills", 
    "ResetAllTankmenSkillsAction", 
    "RestoreExchangeCreditsMeta", 
    "SYSTEM_MESSAGES", 
    "SellItemAction", 
    "SellMultipleItems", 
    "SetEquipmentSlotType", 
    "SetEquipmentSlotTypeProcessor", 
    "SoftException", 
    "SwitchPrebattleAmmoPanelAvailability", 
    "SwitchPrebattleAmmoPanelAvailabilityAction", 
    "SystemMessages", 
    "TankmanAddSkills", 
    "TankmanBerthsBuyer", 
    "TankmanBuyAndEquipAction", 
    "TankmanChangePassport", 
    "TankmanChangePassportAction", 
    "TankmanChangeRole", 
    "TankmanChangeRoleAction", 
    "TankmanDismiss", 
    "TankmanDismissAction", 
    "TankmanEquip", 
    "TankmanEquipAction", 
    "TankmanFreeToOwnXpConvertor", 
    "TankmanRecruitAndEquip", 
    "TankmanRestore", 
    "TankmanRestoreAction", 
    "TankmanRetraining", 
    "TankmanRetrainingAction", 
    "TankmanUnload", 
    "TankmanUnloadAction", 
    "TankmenJunkConverter", 
    "TmanAddSkillsAction", 
    "TransferTankmanXP", 
    "TransferTankmanXPAction", 
    "UnlockItemAction", 
    "UnlockItemActionWithResult", 
    "UnlockStats", 
    "UpgradeOptDeviceAction", 
    "UseCrewBookAction", 
    "UseCrewBookProcessor", 
    "UseFreeXpToTankman", 
    "VehicleAutoFillLayoutAction", 
    "VehicleBuyAction", 
    "VehicleRepairAction", 
    "VehicleRepairer", 
    "VehicleSlotBuyer", 
    "Waiting", 
    "ZERO_MONEY", 
    "_UnlockItem", 
    "_logger", 
    "_needExchangeForBuy", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "allEqual", 
    "backport", 
    "canBuyWithGoldExchange", 
    "chain", 
    "decorators", 
    "dependency", 
    "first", 
    "future_async", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "g_techTreeDP", 
    "getDemountKitForOptDevice", 
    "getGUIPrice", 
    "getGunCD", 
    "getInstallerProcessor", 
    "getVehicleShellsLayoutPrice", 
    "listvalues", 
    "logging", 
    "makeSuccess", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "partial", 
    "personal_reserves_dialogs", 
    "pushMessagesFromResult", 
    "shared_events", 
    "showBuyGoldForPersonalReserves", 
    "showBuyGoldForSlot", 
    "showDeconstructionDeviceDialog", 
    "showDeconstructionMultDeviceDialog", 
    "showInventoryMsg", 
    "showMessage", 
    "showShopMsg", 
    "showUnlockMsg", 
    "tryToLoadDefaultShellsLayout", 
    "typing", 
    "unlock", 
    "utilsCanBuyBooster", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.AccountSettings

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

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.gui_items.items_actions.actions.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.gui_items.items_actions.actions.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.gui_items.items_actions.actions.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AmmunitionBuyAndInstall__confirmOnlyExchange", 
    "_AmmunitionBuyAndInstall__itemsCache", 
    "_changedItems", 
    "_confirm", 
    "_vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoFillVehicleLayoutProcessor__getConsumablesRaw", 
    "_AutoFillVehicleLayoutProcessor__getPrice", 
    "_AutoFillVehicleLayoutProcessor__getShellsRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getConsumablesRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getShellsRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** Ballistics and Shells, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.items_actions.actions.BuyAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_mayObtainForMoney", 
    "_mayObtainWithMoneyExchange", 
    "tradeIn"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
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

### gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BuyAndInstallBattleBoostersProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor"
}

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buyAndInstallItemProcessorCls", 
    "buyAndInstallItem", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.InstallItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction._buyAndInstallItemProcessorCls

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.buyAndInstallItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BuyAndInstallShells__confirmOnlyExchange", 
    "_BuyAndInstallShells__itemsCache", 
    "_BuyAndInstallShells__price", 
    "_BuyAndInstallShells__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShells"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyAndInstallShells"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattleAbilities__skillIDs", 
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilities._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilities"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_request", 
    "_requestChain"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._requestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.BuyBerthsAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyBerthsAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyBerthsAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BuyVehicleSlotAction__DEFAULT_FLOW", 
    "_BuyVehicleSlotAction__NO_ENOUGH_CREDITS_FLOW", 
    "_BuyVehicleSlotAction__NO_ENOUGH_GOLD_FLOW", 
    "_BuyVehicleSlotAction__checkMoney", 
    "_BuyVehicleSlotAction__itemsCache", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction._BuyVehicleSlotAction__checkMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.CachedItemAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.Callable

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

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.gui_items.items_actions.actions.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.Callable"
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChangeVehicleSetupEquipments__groupID", 
    "_ChangeVehicleSetupEquipments__layoutIdx", 
    "_request", 
    "_skipRentalIsOver"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._skipRentalIsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DeconstructMultOptDevice__sortItemsKey", 
    "_action", 
    "_confirm", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._DeconstructMultOptDevice__sortItemsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DiscardPairsProcessor__modIDs", 
    "_DiscardPairsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DiscardPostProgressionPairs__modIDs", 
    "_DiscardPostProgressionPairs__stepIDs", 
    "_DiscardPostProgressionPairs__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExchangeCreditsSingleItemMeta__checkInventory", 
    "_getSubmitterType", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta"
}

**Additional Topics:** Damage and Destruction, User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.GroupedItemAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_groupID", 
    "_groupSize", 
    "_pushGroupedMessages"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.CachedItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.GroupedItemAction._pushGroupedMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider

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

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.items_actions.actions.IWotPlusController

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

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.items_actions.actions.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_InstallBattleAbilitiesProcessor__epicMetaGameCtrl", 
    "_InstallBattleAbilitiesProcessor__getCurrentSkills", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.InstallItemAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "installItem"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.InstallItemAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.InstallItemAction.installItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.InstallItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemSellSpec(typeIdx, intCD, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "intCD", 
    "typeIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemSellSpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemSellSpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ItemSellSpec.typeIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.items_actions.actions.ItemSellSpec"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ModuleBuyAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ModuleBuyAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleBuyAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ModuleDeconstruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleSeller"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.ModuleDeconstruct._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ModuleDeconstruct"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MultItemsDeconstructionProcessorMessage__items", 
    "_getMsgCtx", 
    "_getOpPrice", 
    "_getOperation", 
    "getNames"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage.getNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getMsgCtx", 
    "_getPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.MultipleModulesSeller"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchasePairProcessor__discardMod", 
    "_PurchasePairProcessor__modID", 
    "_PurchasePairProcessor__stepID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePairProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PurchasePostProgressionPair__modificationID", 
    "_PurchasePostProgressionPair__stepID", 
    "_PurchasePostProgressionPair__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchaseStepsProcessor__getPrice", 
    "_PurchaseStepsProcessor__price", 
    "_PurchaseStepsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.R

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

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA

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

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.RequestState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestState__states", 
    "inProcess", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.RequestState.inProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.RequestState.received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.RequestState.sent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.RequestState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailabilityAction__enabled", 
    "_SwitchPrebattleAmmoPanelAvailabilityAction__groupID", 
    "_SwitchPrebattleAmmoPanelAvailabilityAction__vehicle", 
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Battle Logic

### gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction"
}

**Additional Topics:** User Interface, Battle Logic

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills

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

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._TankmanAddSkills__getSysMsgKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.items_actions.actions.TankmanAddSkills._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanAddSkills"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FREE_INDEX", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanChangeRole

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanChangeRole._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanChangeRole"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanDismiss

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanDismiss._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanDismiss"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRestoreAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRestoreAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRestoreAction"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetraining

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._TankmanRetraining__sysMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetraining._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetraining"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanUnloadAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.GroupedItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmanUnloadAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmanUnloadAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TankmenJunkConverter"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.UnlockItemAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_UnlockItemAction__doUnlockItem", 
    "_UnlockItemAction__unlockItem", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__doUnlockItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__unlockItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_UnlockItemActionWithResult__unlockAsyncItem", 
    "doAsyncAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions._UnlockItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult.doAsyncAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.gui_items.items_actions.actions.UnlockStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UnlockStats"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_UpgradeOptDeviceAction__itemsCache", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_makeSuccessData", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedRequestProcessor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._makeSuccessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_showResult", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction._showResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_mayObtainForMoney", 
    "_mayObtainWithMoneyExchange", 
    "_showVehicleBuyDialog", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction._showVehicleBuyDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleBuyAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleBuyAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.VehicleRepairAction._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.VehicleRepairAction"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.items_actions.actions._needExchangeForBuy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.chain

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

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.chain"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.items_actions.actions.chain"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.gui_items.items_actions.actions.getDemountKitForOptDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.getGUIPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.getInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.items_actions.actions.getVehicleShellsLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.items_actions.actions.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.partial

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

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.pushMessagesFromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultMsg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.showInventoryMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.showMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.items_actions.actions.showShopMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanBerthsBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec.count (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec.intCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec._make (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec.typeIdx (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec._replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemSellSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemSellSpec._asdict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailabilityAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._DeconstructMultOptDevice__sortItemsKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructMultOptDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.chain - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.chain - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.chain.next (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ChangeVehicleSetupEquipments._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBerthsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBerthsAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyBerthsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.CachedItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePostProgressionPair._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DiscardPostProgressionPairs._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getConsumablesRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AutoFillVehicleLayoutProcessor._AutoFillVehicleLayoutProcessor__getShellsRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestoreAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRestoreAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRestoreAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultipleModulesSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultipleModulesSeller._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRetraining._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRetraining._TankmanRetraining__sysMessagePrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetraining - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRetraining._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeCreditsForSlotMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnloadAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanUnloadAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanUnloadAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleRepairAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleRepairAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockStats - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockStats.getVehXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockStats - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRetrainingAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DiscardPairsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._requestChain (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleAutoFillLayoutAction._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Callable - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Callable._gorg (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GroupedItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.GroupedItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction._pushGroupedMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallItemAction.installItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UpgradeOptDeviceAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanBuyAndEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanEquip (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShells - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShells._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeCreditsSingleItemMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__unlockItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockItemAction._UnlockItemAction__doUnlockItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRole - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRole - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangeRole._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FillAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleDeconstruct - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleSeller (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleDeconstruct - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleDeconstruct._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallOptDevices._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RequestState - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestState.received (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestState.sent (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestState - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestState.inProcess (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAction._mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoostersProcessor._BuyAndInstallBattleBoostersProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanAddSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanAddSkills._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanAddSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanAddSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanAddSkills._TankmanAddSkills__getSysMsgKey (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TransferTankmanXPAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmenJunkConverter - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmenJunkConverter._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ModuleBuyAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleBuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleBuyAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ConvertJunkTankmenAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePairProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.BuyAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleBuyAction._showVehicleBuyDialog (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleBuyAction._mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleBuyAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleBuyAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallBattleBoosters._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._TankmanRecruitAndEquip__getSysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRecruitAndEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilities - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBattleAbilities - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyBattleAbilities._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.InstallItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.buyAndInstallItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction._buyAndInstallItemProcessorCls (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.LocalSellModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.techtree.unlock (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyVehicleSlotAction._BuyVehicleSlotAction__checkMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseCrewBookProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ResetAllTankmenSkills._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._InstallBattleAbilitiesProcessor__getCurrentSkills (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilitiesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.ItemDeconstructionProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage.getNames (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.MultItemsDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult - **INHERITS** -> gui.shared.gui_items.items_actions.actions._UnlockItem (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult._UnlockItemActionWithResult__unlockAsyncItem (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UnlockItemActionWithResult.doAsyncAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanDismiss._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanDismiss._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismiss - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanDismiss._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquipAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanEquipAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDeviceInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDeviceInstaller._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction.sellModule (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallWithOptionalSellItemAction._getItemToBeReplaced (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SetEquipmentSlotTypeProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.scale (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.formatters (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGuiLoader.tutorial (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.submit (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__onStatsChanged (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActualPrices (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta._BuyModuleMeta__getMaxCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getActionVO (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyModuleMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SetEquipmentSlotType._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestore - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanRestore - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRestore._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanRestore - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanRestore._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RequestCriteria - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RequestCriteria.getConditions (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RequestCriteria - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.RequestCriteria.conditions (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanFreeToOwnXpConvertor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ChangeSetupEquipmentsIndex._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ConvertBlueprintFragmentProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleSeller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleSeller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleSeller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeXpMeta.destroy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ExchangeXpMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.DeconstructOptDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.DeconstructOptDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canReplace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isPremium (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isReplacement (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.isUpgrade (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ActivateBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction.canActivate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction.skipConfirm (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction.isAsync (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._createPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._itemValidatorCls (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__onBlueprintsModeChanged (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__clear (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._itemConfirmatorCls (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._isEnoughXpToUnlock (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions._UnlockItem - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions._UnlockItem._UnlockItem__getCostCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SellItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SellItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SellItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RemoveOptionalDevice._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquip - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanEquip._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanEquip - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanEquip._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **INHERITS** -> gui.shared.gui_items.items_actions.actions.ActivateBoosterAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.canBuyBooster (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.waitForClientUpdate (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster._BuyAndActivateBooster__checkBoosterCount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndActivateBooster.handleGoldPurchase (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanDismissAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanDismissAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanDismissAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangePassportAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ITradeInController - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.CommonModuleInstallProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.EquippedModernizedDeviceDestroyProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP - **INHERITS** -> gui.shared.gui_items.Tankman.BaseBookConvertingFormatter (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TransferTankmanXP._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TransferTankmanXP._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TransferTankmanXP - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TransferTankmanXP._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.intCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._make (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.typeIdx (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec._asdict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructSpec.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterActivator._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterActivator - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangeRoleAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SwitchPrebattleAmmoPanelAvailability._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__formatValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._PurchaseVehSkillTreeSteps__getXPShortage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchaseVehSkillTreeSteps._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SellMultipleItems - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.SellMultipleItems - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.SellMultipleItems.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.PurchasePostProgressionSteps._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction.isAsync (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._showResult (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.TankmanEquipAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.QuickServiceTankmanEquipAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getOperation (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ItemDeconstructionProcessorMessage._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleRepairer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleRepairer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.VehicleRepairer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.VehicleRepairer._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.InstallBattleAbilities - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.InstallBattleAbilities._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FillingAllUntrainedPerksProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TmanAddSkillsAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._confirm (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.FrontlineInstallReserves._action (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseFreeXpToTankman._pushGroupedMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ModuleUpgradeProcessor._getMsgCtx (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.OptDevicesInstaller - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.OptDevicesInstaller._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload - **INHERITS** -> gui.shared.gui_items.processors.GroupedRequestProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanUnload._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__sysMsgPrefix (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanUnload._TankmanUnload__tmanQuantity (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanUnload - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanUnload._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.get (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.items_actions.actions.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.items (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.ChangeVehicleNationAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangePassport._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangePassport._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangePassport._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.TankmanChangePassport - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.TankmanChangePassport._TankmanChangePassport__hasUniqueData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.UseCrewBookAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.GroupedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.UseCrewBookAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.UseCrewBookAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyBoosterAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.CachedItemAction (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyBoosterAction - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyBoosterAction.doAction (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterBuyer._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterBuyer._getOpPrice (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BoosterBuyer - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BoosterBuyer._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleBuyer (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__makeConflictMsg (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._BuyAndInstallItemProcessor__getAdditionalMessages (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._formApplyMessage (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._storeConfirmatorPluginCls (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._getItemConfirmationData (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._installConfirmatorPluginCls (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallShellsProcessor._BuyAndInstallShellsProcessor__getShellsRaw (Runtime class dictionary)