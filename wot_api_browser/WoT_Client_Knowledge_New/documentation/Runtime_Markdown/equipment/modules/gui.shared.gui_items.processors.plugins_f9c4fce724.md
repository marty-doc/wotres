# gui.shared.gui_items.processors.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.plugins
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:53

## Objects

### gui.shared.gui_items.processors.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 165, 
  "attribute_names": [
    "AccountSettings", 
    "AsyncConfirmator", 
    "AsyncDialogConfirmator", 
    "AsyncValidator", 
    "AutoReturnValidator", 
    "AwaitConfirmator", 
    "BadgesValidator", 
    "BattleAbilitiesValidator", 
    "BattleBoosterConfirmator", 
    "BattleBoosterValidator", 
    "BattleBoostersInstallValidator", 
    "BigWorld", 
    "BoosterActivateValidator", 
    "BufferOverflowConfirmator", 
    "BuyAndInstallConfirmator", 
    "CheckBoxConfirmator", 
    "CheckBoxDialogMeta", 
    "CollectibleVehiclesValidator", 
    "CompatibilityInstallValidator", 
    "CompatibilityRemoveValidator", 
    "CompatibilityValidator", 
    "ConsumablesInstallValidator", 
    "Currency", 
    "CustomizationPurchaseValidator", 
    "DIALOG_BUTTON_ID", 
    "DemountDeviceConfirmator", 
    "DestroyDeviceConfirmator", 
    "DialogAbstractConfirmator", 
    "DialogButtons", 
    "DialogResult", 
    "DialogsInterface", 
    "DiscardSuitableOperationValidator", 
    "DismountForDemountKitValidator", 
    "EMPTY_ITEM", 
    "EXT_MONEY_UNDEFINED", 
    "EliteVehiclesValidator", 
    "ExchangeValidator", 
    "ExperiencePostProgressionValidator", 
    "ExtendedGuiItemEconomyCode", 
    "FreeTankmanValidator", 
    "FreeToDemountValidator", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GroupOperationsValidator", 
    "HtmlMessageConfirmator", 
    "HtmlMessageDialogMeta", 
    "HtmlMessageLocalDialogMeta", 
    "I18nConfirmDialogMeta", 
    "I18nInfoDialogMeta", 
    "I18nMessageAbstractConfirmator", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_EDITOR", 
    "IWotPlusController", 
    "IconDialogMeta", 
    "IconMessageConfirmator", 
    "IconPriceDialogMeta", 
    "IconPriceMessageConfirmator", 
    "IsLongDisconnectedFromCenter", 
    "LayoutInstallValidator", 
    "MAX_DISCOUNT_VALUE", 
    "MessageConfirmator", 
    "MessageInformator", 
    "ModuleBuyerConfirmator", 
    "ModuleConfigValidator", 
    "ModuleTypeValidator", 
    "ModuleValidator", 
    "MoneyValidator", 
    "OptionalDevice", 
    "OptionalDevicesInstallValidator", 
    "PAUSABLE_OPERATIONS_IDS", 
    "PMActivateSameCampaignValidator", 
    "PMActiveCampaignValidator", 
    "PMConfirmationDialogMeta", 
    "PMDiscardConfirmator", 
    "PMDismissWithProgressConfirmator", 
    "PMFreeTokensValidator", 
    "PMLockedByOperation", 
    "PMLockedByVehicle", 
    "PMPawnConfirmator", 
    "PMPawnValidator", 
    "PMProgressResetConfirmator", 
    "PMRewardValidator", 
    "PMSelectConfirmator", 
    "PMSlotsValidator", 
    "PMValidator", 
    "PM_BRANCH", 
    "PM_SUIT_OP_PLUGIN_ERR_RESPONSE", 
    "PauseSuitableOperationValidator", 
    "PluginResult", 
    "PostProgressionChangeSetupValidator", 
    "PostProgressionDiscardPairsValidator", 
    "PostProgressionPurchasePairValidator", 
    "PostProgressionPurchaseStepsValidator", 
    "PostProgressionSetSlotTypeValidator", 
    "PostProgressionStateValidator", 
    "PostProgressionStepsValidator", 
    "PreviousCrewValidator", 
    "ProcessorPlugin", 
    "PurchaseProvider", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "ResDialogBuilder", 
    "SM_TYPE", 
    "SeasonType", 
    "ShellsInstallValidator", 
    "SingleDialogResult", 
    "SoftException", 
    "SyncValidator", 
    "SystemMessages", 
    "TankmanAddSkillValidator", 
    "TankmanAddSkillsValidator", 
    "TankmanChangePassportValidator", 
    "TankmanDropSkillValidator", 
    "TankmanLockedValidator", 
    "TmenXPAcceleratorConfirmator", 
    "TurretCompatibilityInstallValidator", 
    "UseAwardSheetDialogMeta", 
    "VEHICLE_TAGS", 
    "VehicleCrewLockedValidator", 
    "VehicleFreeLimitConfirmator", 
    "VehicleLockValidator", 
    "VehicleRoleValidator", 
    "VehicleSellValidator", 
    "VehicleSellsLeftValidator", 
    "VehicleSlotsConfirmator", 
    "VehicleTradeInValidator", 
    "VehicleValidator", 
    "Waiting", 
    "WalletValidator", 
    "_EventsCacheValidator", 
    "_logger", 
    "_wrapHtmlMessage", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "formatDeletedTankmanStr", 
    "future_async", 
    "getDemountKitForOptDevice", 
    "isAvailableForPurchase", 
    "isLongDisconnectedFromCenter", 
    "logging", 
    "lrange", 
    "makeError", 
    "makeHtmlString", 
    "makeSuccess", 
    "namedtuple", 
    "partial", 
    "showWarning", 
    "skills_constants", 
    "tankmen", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AccountSettings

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

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.plugins.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.processors.plugins.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.processors.plugins.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.plugins.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### gui.shared.gui_items.processors.plugins.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### gui.shared.gui_items.processors.plugins.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.AsyncConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AsyncConfirmator"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncConfirmator.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AsyncConfirmator"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_confirm", 
    "_makeConfirm", 
    "getResult"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.AsyncConfirmator"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator._makeConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### gui.shared.gui_items.processors.plugins.BattleBoosterValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleBoosterValidator__lobbyContext", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.shared.gui_items.processors.plugins.BattleBoosterValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.BattleBoosterValidator"
}

### gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator._gfMakeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getButtonsSubmitCancel", 
    "getCheckBoxButtonLabel", 
    "getCheckBoxSelected", 
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getButtonsSubmitCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getCheckBoxButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.processors.plugins.CompatibilityValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_checkCompatibility", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CompatibilityValidator._checkCompatibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CompatibilityValidator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CompatibilityValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CompatibilityValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.IconMessageConfirmator"
  ]
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator._gfMakeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.ExtendedGuiItemEconomyCode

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.plugins.FreeTankmanValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.FreeTankmanValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.FreeTankmanValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.plugins.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.plugins.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IGoodiesCache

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IGoodiesCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.IconDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventType", 
    "getIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconDialogMeta"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconDialogMeta.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_IconPriceDialogMeta__calcAction", 
    "_IconPriceDialogMeta__calcMessagePrice", 
    "getAction", 
    "getEventType", 
    "getMessagePrice"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IconDialogMeta"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta._IconPriceDialogMeta__calcAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconPriceDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta._IconPriceDialogMeta__calcMessagePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconPriceDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconPriceDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconPriceDialogMeta"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getMessagePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.IconPriceDialogMeta"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.LayoutInstallValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getInstalled", 
    "_getItemType", 
    "_getLayout", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.LayoutInstallValidator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.LayoutInstallValidator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.LayoutInstallValidator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.LayoutInstallValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.LayoutInstallValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.ModuleTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.ModuleTypeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.ModuleTypeValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.gui_items.processors.plugins.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.plugins.OptionalDevice"
}

### gui.shared.gui_items.processors.plugins.PMDiscardConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMDiscardConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMDiscardConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMFreeTokensValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins._EventsCacheValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMFreeTokensValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMFreeTokensValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.PMLockedByVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins._EventsCacheValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.PMLockedByVehicle._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMLockedByVehicle"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### gui.shared.gui_items.processors.plugins.PMPawnConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_activeHandler", 
    "_makeMeta", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMPawnConfirmator._activeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMPawnConfirmator"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMPawnConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMPawnConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.PMValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PMValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PostProgressionChangeSetupValidator__groupID", 
    "_PostProgressionChangeSetupValidator__vehicle", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Security and Validation

### gui.shared.gui_items.processors.plugins.RES_ICONS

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.plugins.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.RES_ICONS"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.SeasonType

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.SeasonType"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.plugins.VehicleValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.plugins.VehicleValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.plugins.VehicleValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### gui.shared.gui_items.processors.plugins.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.getDemountKitForOptDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optDevice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.partial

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.plugins.showWarning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.IconMessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DestroyDeviceConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IconDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IconDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconDialogMeta.getEventType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconDialogMeta.getIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.AsyncConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator.getResult (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncDialogConfirmator._makeConfirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMDiscardConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMDiscardConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMDiscardConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleCrewLockedValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.level (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CustomizationPurchaseValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AsyncConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncConfirmator.confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ModuleTypeValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ModuleTypeValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ModuleTypeValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IconDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceDialogMeta._IconPriceDialogMeta__calcMessagePrice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getMessagePrice (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceDialogMeta._IconPriceDialogMeta__calcAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getEventType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconPriceDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceDialogMeta.getAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMFreeTokensValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins._EventsCacheValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMFreeTokensValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMFreeTokensValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CompatibilityValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CompatibilityValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CompatibilityValidator._checkCompatibility (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CompatibilityValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CompatibilityValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.SeasonType - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.LayoutInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.LayoutInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.LayoutInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.LayoutInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.LayoutInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.FreeTankmanValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.FreeTankmanValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.FreeTankmanValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMLockedByVehicle - **INHERITS** -> gui.shared.gui_items.processors.plugins._EventsCacheValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMLockedByVehicle - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMLockedByVehicle._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEventsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionChangeSetupValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getCheckBoxSelected (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getEventType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getButtonsSubmitCancel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxDialogMeta.getCheckBoxButtonLabel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ModuleBuyerConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BuyAndInstallConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ExtendedGuiItemEconomyCode - **INHERITS** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMPawnConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMPawnConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMPawnConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMPawnConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMPawnConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoosterValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BattleBoosterValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoosterValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.convert (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AccountSettings - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.EliteVehiclesValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.EliteVehiclesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.EliteVehiclesValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionDiscardPairsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionDiscardPairsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionDiscardPairsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMActivateSameCampaignValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins._EventsCacheValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMActivateSameCampaignValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMActivateSameCampaignValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.WalletValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.WalletValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.WalletValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TankmanAddSkillValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TankmanAddSkillValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TankmanAddSkillValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TankmanLockedValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TankmanLockedValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TankmanLockedValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.plugins.ExperiencePostProgressionValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ExperiencePostProgressionValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ExperiencePostProgressionValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleAbilitiesValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ExchangeValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ExchangeValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ExchangeValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TankmanDropSkillValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TankmanDropSkillValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TankmanDropSkillValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.SyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SyncValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SyncValidator.validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleSellsLeftValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleSellsLeftValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleSellsLeftValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AwaitConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AwaitConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AwaitConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AwaitConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AwaitConfirmator.confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PurchaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PurchaseProvider - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PurchaseProvider - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PurchaseProvider - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.OptionalDevicesInstallValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMLockedByOperation - **INHERITS** -> gui.shared.gui_items.processors.plugins._EventsCacheValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMLockedByOperation - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMLockedByOperation._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PluginResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.PluginResult.success (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PluginResult._make (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.PluginResult.errorMsg (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.PluginResult.ctx (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PluginResult._replace (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PluginResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PluginResult._asdict (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DemountDeviceConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.IconPriceMessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DemountDeviceConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DemountDeviceConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMActiveCampaignValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins._EventsCacheValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMActiveCampaignValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMActiveCampaignValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ResDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ResDialogBuilder - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ResDialogBuilder - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ResDialogBuilder - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ModuleValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ModuleValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ModuleValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ShellsInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ShellsInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ShellsInstallValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ShellsInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ShellsInstallValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ShellsInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ShellsInstallValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BadgesValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BadgesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BadgesValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CompatibilityInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.CompatibilityValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CompatibilityInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CompatibilityInstallValidator._checkCompatibility (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.FreeToDemountValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.FreeToDemountValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.FreeToDemountValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TankmanAddSkillsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.TankmanAddSkillValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TankmanAddSkillsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TankmanAddSkillsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AsyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AsyncValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AsyncValidator.validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TurretCompatibilityInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TurretCompatibilityInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TurretCompatibilityInstallValidator._checkCompatibility (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TurretCompatibilityInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TurretCompatibilityInstallValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.I18nInfoDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IWotPlusController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.MessageInformator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.MessageInformator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.MessageInformator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMProgressResetConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMProgressResetConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMProgressResetConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CollectibleVehiclesValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CollectibleVehiclesValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CollectibleVehiclesValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionPurchasePairValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionPurchasePairValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionPurchasePairValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleLockValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleLockValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleLockValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleRoleValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleRoleValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleRoleValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogResult._make (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogResult._replace (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogResult._asdict (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.DialogResult.data (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.DialogResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.DialogResult.result (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.DismountForDemountKitValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DismountForDemountKitValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DismountForDemountKitValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Waiting - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionStepsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionStepsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionStepsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.IconPriceMessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IconPriceMessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconPriceMessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.HtmlMessageLocalDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.HtmlMessageDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.GroupOperationsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.GroupOperationsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.GroupOperationsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CheckBoxConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxConfirmator._setSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxConfirmator._getSetting (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CheckBoxConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CheckBoxConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleFreeLimitConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.MessageInformator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleFreeLimitConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleFreeLimitConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins._EventsCacheValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionSetSlotTypeValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionSetSlotTypeValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionSetSlotTypeValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TmenXPAcceleratorConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.AwaitConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TmenXPAcceleratorConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TmenXPAcceleratorConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMConfirmationDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IconDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMConfirmationDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMConfirmationDialogMeta.getEventType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IsLongDisconnectedFromCenter - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IsLongDisconnectedFromCenter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IsLongDisconnectedFromCenter._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.ProcessorPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ProcessorPlugin - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin.TYPE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMSelectConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.CheckBoxConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMSelectConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMSelectConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.MoneyValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.MoneyValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.MoneyValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BufferOverflowConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BufferOverflowConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BufferOverflowConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getInfoText (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getCancelButtonLabel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getQuest (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getWarningText (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getTitle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getIcon (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getPawnCost (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getTotalText (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getSubmitButtonLabel (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getEventType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getFreeSheets (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.UseAwardSheetDialogMeta.getNeededText (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.processors.plugins.PMRewardValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMRewardValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMRewardValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoosterConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BattleBoosterConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoosterConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoosterConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoosterConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.HtmlMessageDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.SimpleDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.HtmlMessageDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.HtmlMessageDialogMeta.getMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.HtmlMessageDialogMeta - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.HtmlMessageDialogMeta.getTitle (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionStateValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionStateValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionStateValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IconMessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IconMessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IconMessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMSlotsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMSlotsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMSlotsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PreviousCrewValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PreviousCrewValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PreviousCrewValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.LayoutInstallValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator._getInstalled (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator._getItemType (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BattleBoostersInstallValidator._getLayout (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PauseSuitableOperationValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PauseSuitableOperationValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PauseSuitableOperationValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleTradeInValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleTradeInValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleTradeInValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.VehicleSellValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleSellValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleSellValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AutoReturnValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.AutoReturnValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AutoReturnValidator.getCrewData (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.AutoReturnValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.AutoReturnValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMDismissWithProgressConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMDismissWithProgressConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMDismissWithProgressConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.SingleDialogResult.busy (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SingleDialogResult._make (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SingleDialogResult._replace (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.SingleDialogResult._asdict (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.SingleDialogResult - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.plugins.SingleDialogResult.result (Runtime property descriptor)
- gui.shared.gui_items.processors.plugins.ModuleConfigValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.ModuleConfigValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.ModuleConfigValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.MessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.MessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PostProgressionPurchaseStepsValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PostProgressionPurchaseStepsValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PostProgressionPurchaseStepsValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DiscardSuitableOperationValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DiscardSuitableOperationValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DiscardSuitableOperationValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.PMPawnValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.PMPawnValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.PMPawnValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.TankmanChangePassportValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.TankmanLockedValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.TankmanChangePassportValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.TankmanChangePassportValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.CompatibilityRemoveValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.CompatibilityValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.CompatibilityRemoveValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.CompatibilityRemoveValidator._checkCompatibility (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.AsyncConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._showDialog (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._dialogsInterfaceMethod (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.plugins.VehicleSlotsConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.MessageInformator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.VehicleSlotsConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.VehicleSlotsConfirmator._activeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.HtmlMessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.HtmlMessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.HtmlMessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins.BoosterActivateValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.plugins.BoosterActivateValidator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.plugins.BoosterActivateValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.plugins - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)